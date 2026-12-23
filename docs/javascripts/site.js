// GitHub Pages 传大文件很慢，PDF 改从 jsDelivr 取
(function () {
  const site = "https://walkindadhh.github.io/notes/";
  const cdn = "https://cdn.jsdelivr.net/gh/WalkinDadHH/notes@gh-pages/";
  const toCdn = (url) => (url.startsWith(site) ? cdn + url.slice(site.length) : url);

  document.querySelectorAll('.md-content a[href*=".pdf"]').forEach((link) => {
    link.href = toCdn(link.href);
  });

  document.querySelectorAll('.md-content iframe[src*=".pdf"]').forEach((frame) => {
    const hint = document.createElement("p");
    hint.className = "pdf-hint";
    hint.textContent = "PDF 显示不出来或加载太慢时，切到图片模式。";
    frame.before(hint);
    frame.src = toCdn(frame.src);
  });
})();

// 首页的运行天数按访问当天计算
(function () {
  const days = document.querySelector("[data-since]");
  if (!days) return;
  const start = new Date(`${days.dataset.since}T00:00:00+08:00`);
  days.textContent = Math.floor((Date.now() - start) / 86400000);
})();

// 标题下显示字数和预计阅读时长，首页和短页面不显示
(function () {
  const article = document.querySelector(".md-content__inner");
  const title = article && article.querySelector("h1");
  if (!title || article.querySelector(".home-hero, .friend-links, .update-log")) return;

  const copy = article.cloneNode(true);
  copy
    .querySelectorAll("h1, .arithmatex, pre, script, style, svg, .headerlink, .exam-tags, .md-source-file")
    .forEach((el) => el.remove());
  const count = copy.textContent.replace(/\s+/g, "").length;
  if (count < 300) return;

  const meta = document.createElement("p");
  meta.className = "page-meta";
  meta.textContent = `约 ${count.toLocaleString("zh-CN")} 字 · 预计阅读 ${Math.ceil(count / 400)} 分钟`;
  title.after(meta);

  // 长文顶部的阅读进度线
  const header = document.querySelector(".md-header");
  if (!header) return;
  const line = document.createElement("div");
  line.className = "reading-progress";
  line.setAttribute("aria-hidden", "true");
  header.append(line);

  let queued = false;
  const update = () => {
    queued = false;
    const range = document.documentElement.scrollHeight - window.innerHeight;
    line.style.transform = `scaleX(${range > 0 ? Math.min(window.scrollY / range, 1) : 0})`;
  };
  const queue = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(update);
  };
  window.addEventListener("scroll", queue, { passive: true });
  window.addEventListener("resize", queue);
  document.addEventListener("toggle", queue, true);
  update();
})();

// 讲解视频按清晰度排了几个来源：R2 上的 4K、R2 上的 1080p、本站自带的 1080p。
// 浏览器只在开头打不开时会自己换来源，这里补上三种情况：设备放 4K 吃力、播到一半出错、长时间收不到数据。
(function () {
  document.querySelectorAll(".md-content video").forEach((video) => {
    const sources = [...video.querySelectorAll("source")];
    if (sources.length < 2) return;
    const urls = sources.map((source) => source.src);
    const last = urls.length - 1;
    const current = () => Math.max(urls.indexOf(video.currentSrc), 0);
    let timer;
    let last4k = null;
    let slow = 0;

    const switchTo = (index) => {
      const time = video.currentTime;
      const playing = !video.paused;
      clearTimeout(timer);
      video.addEventListener(
        "loadedmetadata",
        () => {
          if (time) video.currentTime = time;
          if (playing) video.play().catch(() => {});
        },
        { once: true }
      );
      video.src = urls[index];
      video.load();
    };

    video.addEventListener("error", () => {
      if (video.error && current() < last) switchTo(current() + 1);
    });

    // 15 秒一点数据都没收到才算断线，网速慢不换
    const buffered = () => {
      let total = 0;
      for (let i = 0; i < video.buffered.length; i++) total += video.buffered.end(i) - video.buffered.start(i);
      return total;
    };
    const watch = () => {
      clearTimeout(timer);
      const before = buffered();
      timer = setTimeout(() => {
        if (video.paused || video.readyState > 2 || current() === last) return;
        if (buffered() > before) watch();
        else switchTo(last);
      }, 15000);
    };
    video.addEventListener("play", watch);
    video.addEventListener("waiting", watch);
    ["playing", "pause"].forEach((name) => video.addEventListener(name, () => clearTimeout(timer)));

    // 手机没有硬件解码时放 4K 会卡、会发烫，直接用 1080p；电脑先放 4K，掉帧多了再换
    const best = sources[0].type;
    if (!best.includes("av01")) return;
    const drops = setInterval(() => {
      if (current() !== 0) return clearInterval(drops);
      if (video.paused || document.hidden || video.readyState < 3) {
        last4k = null;
        return;
      }
      const now = video.getVideoPlaybackQuality();
      if (last4k) {
        const total = now.totalVideoFrames - last4k.totalVideoFrames;
        const lost = now.droppedVideoFrames - last4k.droppedVideoFrames;
        slow = total > 60 && lost / total > 0.2 ? slow + 1 : 0;
        if (slow === 2) switchTo(1);
      }
      last4k = now;
    }, 4000);

    if (!navigator.mediaCapabilities || !matchMedia("(pointer: coarse)").matches) return;
    navigator.mediaCapabilities
      .decodingInfo({
        type: "file",
        video: { contentType: best, width: 3840, height: 2160, bitrate: 2500000, framerate: 60 },
      })
      .then((info) => {
        if (!(info.supported && info.smooth && info.powerEfficient) && current() === 0) switchTo(1);
      })
      .catch(() => {});
  });
})();

console.log("%c流离之人，追逐幻影。%c\nψ = U (r − a²/r) sin θ", "color:#b5331f;font-size:14px", "color:#565b66");
