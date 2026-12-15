// 自动控制理论。浏览器与无脚本、打印版共用解析式。
// 在本目录运行 node diagrams.js 可重新生成全部 SVG。
(() => {
  "use strict";
  const { log10, sqrt, exp, sin, cos, atan, PI, abs, hypot, min, max } = Math;
  const ink = "#192e43",
    blue = "#145da0",
    teal = "#006d62",
    red = "#b43f1d",
    grey = "#586e80",
    grid = "#dbe3e8";
  const fmt = (x, d = 2) => (abs(x) < 0.5 * 10 ** -d ? 0 : x).toFixed(d).replace("-", "−");
  const r = (x) => Math.round(x * 100) / 100;
  const samples = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
  const rad = "ω  /  (rad/s)";
  function zero(fn, a, b) {
    if (fn(a) === 0) return a;
    if (fn(b) === 0) return b;
    const sign = fn(a) > 0;
    for (let i = 0; i < 60; i++) {
      const m = (a + b) / 2;
      if (fn(m) > 0 === sign) a = m;
      else b = m;
    }
    return (a + b) / 2;
  }
  function draw(id, v, small = false) {
    let W = small ? 474 : 680,
      H = 410,
      body = "",
      readout = "",
      count = 0;
    const font = small ? 20 : 18;
    function group(name, f) {
      body += '<g id="' + id + "-" + name + '">';
      f();
      body += "</g>";
    }
    function path(d, c = ink, w = 2, dash = "", fill = "none") {
      body +=
        '<path d="' +
        d +
        '" fill="' +
        fill +
        '" stroke="' +
        c +
        '" stroke-width="' +
        w +
        '" stroke-linejoin="round" stroke-linecap="round" ' +
        (dash ? 'stroke-dasharray="' + dash + '"' : "") +
        "/>";
    }
    function poly(points, ...style) {
      path("M" + points.map(([x, y]) => r(x) + "," + r(y)).join(" "), ...style);
    }
    function line(x, y, u, t, ...style) {
      poly(
        [
          [x, y],
          [u, t],
        ],
        ...style,
      );
    }
    function label(x, y, t, c = ink, anchor = "middle", size = font) {
      body +=
        '<text x="' +
        r(x) +
        '" y="' +
        r(y + size * 0.33) +
        '" text-anchor="' +
        anchor +
        '" font-size="' +
        size +
        '" fill="' +
        c +
        '">' +
        t +
        "</text>";
    }
    function dot(x, y, c = teal, radius = 5, open = false) {
      body +=
        '<circle cx="' +
        r(x) +
        '" cy="' +
        r(y) +
        '" r="' +
        radius +
        '" fill="' +
        (open ? "white" : c) +
        '" stroke="' +
        c +
        '" stroke-width="2.3"/>';
    }
    function cross(x, y, c = red, s = 7) {
      for (let k of [-1, 1]) line(x - s, y - k * s, x + s, y + k * s, c, 3.4);
    }
    function head(x, y, u, t, c = ink, s = 11) {
      const a = Math.atan2(t - y, u - x),
        b = a + PI;
      const p = (d) => [u + s * cos(b + d), t + s * sin(b + d)];
      poly([p(0.46), [u, t], p(-0.46)], c, 1, "", c);
    }
    function arrow(x, y, u, t, c = ink) {
      line(x, y, u, t, c, 2.2);
      head(x, y, u, t, c);
    }
    function frame([l, t, right, b], [lo, hi, bot, top], xt, yt, xUnit, yUnit, log = false) {
      const f = log ? log10 : (x) => x;
      const X = (x) => l + ((right - l) * (f(x) - f(lo))) / (f(hi) - f(lo)),
        Y = (y) => b - ((b - t) * (y - bot)) / (top - bot);
      const clip = id + "-plot-" + ++count;
      body +=
        '<defs><clipPath id="' +
        clip +
        '"><rect x="' +
        l +
        '" y="' +
        t +
        '" width="' +
        (right - l) +
        '" height="' +
        (b - t) +
        '"/></clipPath></defs>';
      group("axes-" + count, () => {
        xt.forEach((x) => {
          line(X(x), t, X(x), b, x === 0 ? ink : grid, x === 0 ? 1.6 : 1);
          if (xUnit) label(X(x), b + 20, String(x).replace("-", "−"));
        });
        yt.forEach((y) => {
          line(l, Y(y), right, Y(y), y === 0 ? ink : grid, y === 0 ? 1.6 : 1);
          label(l - 10, Y(y), String(y).replace("-", "−"), ink, "end");
        });
        line(l, t, l, b, grey, 1.3);
        line(l, b, right, b, grey, 1.3);
        if (xUnit) label((l + right) / 2, b + 53, xUnit);
        label(l, t - 23, yUnit, ink, "start");
      });
      function curve(points, c = blue, dash = "", width = 3.5) {
        body += '<g clip-path="url(#' + clip + ')">';
        poly(
          points.map(([x, y]) => [X(x), Y(y)]),
          c,
          width,
          dash,
        );
        body += "</g>";
      }
      function trace(fn, c = blue, dash = "", n = 320) {
        curve(
          samples(n, (z) => {
            const x = log ? lo * (hi / lo) ** z : lo + (hi - lo) * z;
            return [x, fn(x)];
          }),
          c,
          dash,
        );
      }
      function guide(x, c = grey) {
        line(X(x), t, X(x), b, c, 1.7, "6 5");
      }
      return { X, Y, curve, trace, guide };
    }
    if (id === "02-feedback") {
      W = 640;
      H = 236;
      group("forward", () => {
        for (let [x, u] of [
          [15, 68],
          [92, 144],
          [238, 295],
          [319, 378],
          [472, 617],
        ])
          arrow(x, 90, u, 90);
        for (let x of [80, 307]) {
          dot(x, 90, ink, 12, true);
          label(x, 90, "+", ink, "middle", 19);
        }
        label(28, 64, "R");
        label(117, 64, "E");
        label(607, 64, "C");
        for (let [x, y, t] of [
          [144, 90, "G₁"],
          [378, 90, "G₂"],
          [260, 188, "H"],
        ]) {
          path("M" + x + " " + (y - 25) + "h94v50h-94Z", blue, 2, "", "#eff6fc");
          label(x + 47, y, t, blue, "middle", 25);
        }
      });
      group("disturbance", () => {
        label(307, 20, "N", red);
        arrow(307, 36, 307, 78, red);
        label(325, 65, "+", red);
      });
      group("feedback", () => {
        dot(548, 90, teal, 4);
        poly(
          [
            [548, 90],
            [548, 188],
            [354, 188],
          ],
          teal,
          2.2,
        );
        head(548, 188, 354, 188, teal);
        poly(
          [
            [260, 188],
            [80, 188],
            [80, 102],
          ],
          teal,
          2.2,
        );
        head(80, 188, 80, 102, teal);
        label(58, 120, "−", red, "middle", 25);
        label(171, 163, "B = HC", teal, "middle", 21);
      });
    }
    if (id === "02-mason") {
      W = 640;
      H = 279;
      const selected = ["", "1abcd", "1ed", "af", "bg", "ch", "efgh", "afch"][v];
      const color = (t, c) => (!v || selected.includes(t) ? c : "#b7c4ce");
      const X = (i) => 35 + i * 114,
        y = 159;
      group("forward", () => {
        [..."1abcd"].forEach((t, i) => {
          const c = color(t, blue);
          arrow(X(i), y, X(i + 1) - 6, y, c);
          label(X(i) + 57, y - 21, t, c, "middle", 24);
        });
      });
      for (let [i, j, t, h, c] of [
        [1, 4, "e", -119, teal],
        [2, 1, "f", 68, red],
        [3, 2, "g", -66, red],
        [4, 3, "h", 68, red],
      ]) {
        group("edge-" + t, () => {
          const k = color(t, c),
            cx = (X(i) + X(j)) / 2,
            cy = y + h * 2;
          path("M" + X(i) + " " + y + " Q" + cx + " " + cy + " " + X(j) + " " + y, k, 2.6);
          const pt = (q) => [X(i) + (X(j) - X(i)) * q, y + 4 * h * q * (1 - q)];
          head(...pt(0.4), ...pt(0.5), k, 13);
          label(cx, y + h + Math.sign(h) * 22, t, k, "middle", 24);
        });
      }
      group("nodes", () => {
        for (let i = 0; i < 6; i++) dot(X(i), y, ink, 4);
        label(35, 187, "R");
        label(605, 187, "C");
      });
      readout = [
        "",
        "P₁ = abcd，所有回路均与它接触。",
        "P₂ = ed，只剩回路 bg 与它不接触，Δ₂ = 1 − bg。",
        "af 与 bg 共用节点，与 ch 不接触。",
        "bg 同时与 af、ch 接触。",
        "ch 与 bg 共用节点，与 af 不接触。",
        "e 跨过两个节点，经 h、g、f 返回起点。",
        "只有 af 与 ch 不接触，特征式中保留乘积 afch。",
      ][v];
    }
    if (id === "03-step") {
      H = 410;
      const z = v === 32 ? sqrt(0.1) : v / 100,
        wn = sqrt(1000),
        wd = wn * sqrt(1 - z * z),
        tp = PI / wd,
        mp = exp(-wn * z * tp);
      const c = (t) => 1 - exp(-wn * z * t) * (cos(wd * t) + ((wn * z) / wd) * sin(wd * t));
      const end = 0.68;
      const { X, Y, trace } = frame(
        [52, 52, W - 22, 335],
        [0, end, 0, 1.65],
        [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
        [0, 0.5, 1, 1.5],
        "t  /  s",
        "c(t)",
      );
      group("band", () => {
        path("M52 " + Y(1.05) + "H" + (W - 22) + "V" + Y(0.95) + "H52Z", "none", 0, "", "#cce9e3");
        line(52, Y(1), W - 22, Y(1), teal, 1, "4 4");
        label(W - 22, 28, "±5% 误差带", teal, "end");
      });
      // Find the last extremum outside the band; the response is monotone until the next extremum.
      let j = 0;
      while (mp ** (j + 1) > 0.05) j++;
      const ts = zero((t) => abs(c(t) - 1) - 0.05, j * tp, (j + 1) * tp);
      group("response", () => {
        trace(c, blue, "", 520);
        const first = zero((t) => c(t) - 0.95, 0, tp);
        if (ts - first > 0.007) dot(X(first), Y(0.95), ink, 4, true);
        line(X(ts), Y(c(ts)), X(ts), 335, teal, 2, "5 5");
        dot(X(ts), Y(c(ts)));
        dot(X(tp), Y(1 + mp), red, 5, true);
        label(X(tp) + 14, Y(1 + mp) - 18, "峰值 " + fmt(1 + mp, 3), red, "start");
        label(X(ts) + 9, Y(0.48), "tₛ", teal, "start", 24);
      });
      readout =
        "超调量 " + fmt(100 * mp) + "%　峰值时间 " + fmt(tp, 3) + " s　调节时间 " + fmt(ts, 3) + " s";
    }
    if (id === "04-locus") {
      W = 520;
      H = 534;
      const d = (-7 + sqrt(13)) / 3,
        F = (x) => x * (x + 3) * (x + 4),
        kd = -F(d),
        K = v === 6 ? kd : v;
      const { X, Y, curve } = frame(
        [48, 49, 498, 463],
        [-7.7, 2.3, -4.6, 4.6],
        [-7, -6, -5, -4, -3, -2, -1, 0, 1, 2],
        [-4, -3, -2, -1, 0, 1, 2, 3, 4],
        "Re s",
        "Im s",
      );
      group("branches", () => {
        for (let h of [-1, 1]) {
          const y = (x) => h * sqrt(max(0, 3 * x * x + 14 * x + 12));
          curve(
            [
              [-7 / 3, 0],
              [0.4, h * sqrt(3) * (0.4 + 7 / 3)],
            ],
            grey,
            "7 6",
            1.7,
          );
          curve(
            samples(140, (z) => {
              const x = d + 2.2 * z * z;
              return [x, y(x)];
            }),
          );
          head(X(-0.98), Y(y(-0.98)), X(-0.89), Y(y(-0.89)), blue, 14);
          dot(X(0), Y(h * sqrt(12)), red, 4);
          label(X(0.54), Y(h * sqrt(12)), h > 0 ? "j√12" : "−j√12", red, "start");
        }
        curve([
          [-7.7, 0],
          [-4, 0],
        ]);
        curve([
          [-3, 0],
          [0, 0],
        ]);
        for (let [a, b] of [
          [-5, -5.8],
          [-2.9, -2.53],
          [-0.28, -0.65],
        ])
          head(X(a), Y(0), X(b), Y(0), blue, 13);
        for (let x of [-4, -3, 0]) cross(X(x), Y(0), ink);
        label(X(-7.3), Y(2.32), "分离点  −1.131", teal, "start");
        arrow(X(-4.6), Y(1.75), X(d) - 5, Y(0) - 6, teal);
        label(X(-7.3), Y(-2.32), "渐近线交点  −7/3", grey, "start");
        arrow(X(-4.5), Y(-1.7), X(-7 / 3), Y(0) + 6, grey);
      });
      const root = zero((x) => F(x) + K, -9, -4),
        u = (-7 - root) / 2;
      const roots =
        K <= kd
          ? [
              [root, 0],
              [K === kd ? d : zero((x) => F(x) + K, -3, d), 0],
              [K === kd ? d : zero((x) => F(x) + K, d, 0), 0],
            ]
          : [
              [root, 0],
              [u, sqrt(3 * u * u + 14 * u + 12)],
              [u, -sqrt(3 * u * u + 14 * u + 12)],
            ];
      group("poles", () =>
        roots.forEach(([x, y]) => {
          dot(X(x), Y(y), red, 8, true);
          dot(X(x), Y(y), red, 2);
        }),
      );
      readout =
        "闭环极点　" +
        fmt(root) +
        "，" +
        (K <= kd
          ? fmt(roots[1][0]) + "，" + fmt(roots[2][0])
          : fmt(u) + " ± " + fmt(roots[1][1]) + "j") +
        "　" +
        (K === 0 || K === 84 ? "临界稳定" : K > 84 ? "不稳定" : K === kd ? "两支重合" : "稳定");
    }
    if (id === "05-bode" || id === "05-reverse") {
      const inverse = id === "05-reverse";
      H = inverse ? 424 : 594;
      const { X, Y, curve, trace, guide } = frame(
        [65, 53, W - 32, inverse ? 350 : 297],
        inverse ? [0.5, 2000, -55, 55] : [0.01, 16, -80, 145],
        inverse ? [1, 10, 100, 1000] : [0.01, 0.1, 1, 10],
        inverse ? [-40, -20, 0, 20, 40] : [-80, -40, 0, 40, 80, 120],
        inverse ? rad : "",
        "L  /  dB",
        true,
      );
      if (!inverse) {
        const approx = (w) =>
          20 * log10(200) - 40 * log10(w) - 20 * max(0, log10(10 * w)) - 20 * max(0, log10(w));
        const exact = (w) => 20 * log10(200 / (w * w * hypot(1, w) * hypot(1, 10 * w)));
        const w = 10 ** (v / 100);
        group("asymptotes", () => {
          for (let x of [0.1, 1]) {
            line(X(x), Y(approx(x)), X(x), 297, grey, 1.5, "5 5");
            dot(X(x), Y(approx(x)), blue, 4);
          }
          curve([0.01, 0.1, 1, 16].map((x) => [x, approx(x)]));
          trace(exact, red, "7 6");
          label(X(0.036), Y(133), "−40", blue);
          label(X(0.34), Y(85), "−60", blue);
          label(X(3.4), Y(21), "−80", blue);
          label(W - 32, 29, "斜率单位  dB/dec", grey, "end");
        });
        // 5-8(2) 两个积分环节贡献 −180°，两项惯性相角按连续相位相加。
        const phase = (x) => -180 - ((atan(x) + atan(10 * x)) * 180) / PI;
        const B = frame(
          [65, 355, W - 32, 522],
          [0.01, 16, -370, -170],
          [0.01, 0.1, 1, 10],
          [-360, -315, -270, -225, -180],
          rad,
          "φ  /  °",
          true,
        );
        group("phase", () => {
          B.trace(phase);
          for (const f of [0.1, 1]) dot(B.X(f), B.Y(phase(f)), blue, 3);
        });
        group("cursor", () => {
          B.guide(w, teal);
          dot(B.X(w), B.Y(phase(w)), teal, 5);
          label(W - 32, 329, "φ = " + fmt(phase(w)) + "°", teal, "end");
          guide(w, teal);
          dot(X(w), Y(approx(w)), blue, 6, true);
          dot(X(w), Y(exact(w)), red, 4);
        });
        readout =
          "渐近值 " +
          fmt(approx(w)) +
          " dB　精确值 " +
          fmt(exact(w)) +
          " dB　相差 " +
          fmt(approx(w) - exact(w)) +
          " dB　相角 " +
          fmt(phase(w)) +
          "°";
      } else {
        const a = sqrt(10),
          b = 100 * a;
        group("intersections", () => {
          curve([
            [0.5, 40 - 40 * log10(0.5)],
            [a, 20],
            [b, -20],
            [2000, -20 - 40 * log10(2000 / b)],
          ]);
          curve(
            [
              [a, 20],
              [30, 40 - 40 * log10(30)],
            ],
            red,
            "6 5",
            2.5,
          );
          for (let [x, y, t] of [
            [a, 20, "ω₁"],
            [b, -20, "ω₂"],
          ]) {
            line(X(x), Y(y), X(x), Y(0), grey, 1.4, "4 4");
            dot(X(x), Y(y), blue, 4);
            label(X(x) + 8, Y(y) - 18, t, blue, "start", 22);
          }
          dot(X(10), Y(0), red, 5, true);
          dot(X(10 * a), Y(0), teal, 5);
          label(X(4), Y(-32), "10", red, "middle", 22);
          arrow(X(4.4), Y(-26), X(10) - 3, Y(0) + 8, red);
          label(X(90), Y(29), "10√10 ≈ 31.6", teal);
          arrow(X(80), Y(23), X(10 * a) + 4, Y(0) - 7, teal);
        });
      }
    }
    if (id === "05-resonance") {
      // 5-9(c) 只改变共轭极点的阻尼。精确幅值含分子 s² 和高频惯性环节。
      H = 425;
      const zeta = v / 100;
      const { X, Y, trace, curve } = frame(
        [64, 52, W - 36, 350],
        [0.08, 125, -30, 54],
        [0.1, 1, 10, 100],
        [-20, 0, 20, 40],
        rad,
        "L  /  dB",
        true,
      );
      const mag = (w) => 20 * log10((10 * w * w) / (hypot(1 - w * w, 2 * zeta * w) * hypot(1, w / 10)));
      group("asymptotes", () => {
        curve(
          [
            [0.08, 20 + 40 * log10(0.08)],
            [1, 20],
            [10, 20],
            [125, 20 - 20 * log10(12.5)],
          ],
          blue,
          "",
          3,
        );
        for (const x of [1, 10]) line(X(x), Y(20), X(x), 350, grey, 1.4, "5 5");
        label(X(0.24), Y(16), "+40", blue);
        label(X(4.3), Y(11), "0", blue);
        label(X(42), Y(20), "−20", blue);
        label(W - 36, 28, "斜率单位  dB/dec", grey, "end");
      });
      group("exact", () => {
        trace(mag, red, "6 4", 1200);
        const level = mag(1);
        line(X(1), Y(20), X(1), Y(level), teal, 2.5);
        dot(X(1), Y(20), blue, 4, true);
        dot(X(1), Y(level), red, 4);
        label(X(1.5), Y(max(level, 33)), fmt(level, 1) + " dB", red, "start");
      });
      readout = "ω = 1 rad/s 时，精确值 " + fmt(mag(1)) + " dB，渐近值 20 dB";
    }
    if (id === "05-counting") {
      // 题 5-11 示意。常数为重绘取值，因子 [a,b] 表示 a+bs。
      const s = [0, 1],
        p = [1, 1],
        q = [-1, 1],
        a = [1, 0.23],
        b = [1, 0.05];
      const examples = [
        [16, [], [p, p, p], [-3, 1.3, -2, 1]],
        [1, [], [s, p, p], [-2.1, 0.45, -2, 0.45]],
        [1, [], [s, s, p], [-2, 0.4, -0.3, 1.35]],
        [1, [[1, 2]], [s, s, p], [-2, 0.4, -1.35, 0.3]],
        [1, [], [s, s, s], [-1.6, 0.45, -0.3, 2]],
        [1, [p, p], [s, s, s], [-2.6, 0.45, -1.3, 1.3]],
        [50, [a, a], [s, p, p, b, b], [-5.6, 0.5, -0.115, 0.094]],
        [2, [], [q], [-2.3, 0.45, -1.3, 0.3]],
        [0.7, [], [q], [-1.4, 0.3, -0.65, 0.25]],
        [1, [], [s, q], [-1.5, 0.4, -0.4, 1.5]],
      ];
      const cols = small ? 2 : 5,
        pw = 202,
        ph = 174;
      W = pw * cols;
      H = (ph * 10) / cols;
      examples.forEach(([gain, num, den, [l, u, d, t]], i) =>
        group("case-" + i, () => {
          const left = pw * (i % cols) + 11,
            top = ph * Math.floor(i / cols) + 42,
            x = (z) => left + ((pw - 22) * (z - l)) / (u - l),
            y = (z) => top + (115 * (t - z)) / (t - d);
          label(
            left + 90,
            top - 22,
            "(" +
              String.fromCharCode(97 + i) +
              ")   P=" +
              Number(i > 6) +
              "   ν=" +
              den.filter((f) => f === s).length,
            ink,
            "middle",
            small ? 20 : 19,
          );
          line(x(l), y(0), x(u), y(0), grey, 1.3);
          line(x(0), y(d), x(0), y(t), grey, 1.3);
          line(x(l), y(0), x(-1), y(0), red, 2.4);
          const pts = [];
          for (let j = 0; j <= 2200; j++) {
            const w = 10 ** ((j * 6) / 2200 - 3);
            let re = gain,
              im = 0;
            for (let [m, n] of num) [re, im] = [m * re - w * n * im, m * im + w * n * re];
            for (let [m, n] of den) {
              const B = w * n,
                D = m * m + B * B;
              [re, im] = [(m * re + B * im) / D, (m * im - B * re) / D];
            }
            if (re >= l && re <= u && im >= d && im <= t) pts.push([x(re), y(im)]);
            else if (pts.length) break;
          }
          const len = [0];
          for (let k = 1; k < pts.length; k++)
            len.push(len[k - 1] + hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]));
          poly(
            pts.filter(
              (_, k) => k === 0 || k === pts.length - 1 || Math.floor(len[k]) !== Math.floor(len[k - 1]),
            ),
            blue,
            2.8,
          );
          for (let ratio of [
            [0.17, 0.78],
            [0.4],
            [0.55],
            [0.55],
            [0.47],
            [0.22, 0.82],
            [0.15, 0.73],
            [0.43],
            [0.53],
            [0.58],
          ][i]) {
            const k = len.findIndex((n) => n >= len.at(-1) * ratio),
              m = len.findIndex((n) => n >= len[k] - 7);
            head(...pts[m], ...pts[k], blue, 12);
          }
          cross(x(-1), y(0), red, 6);
        }),
      );
    }
    if (id === "05-nyquist" || id === "05-margins") {
      const K = v / 100,
        wg = 1 / sqrt(2),
        mag = (w) => 20 * log10(K / (w * hypot(1, w) * hypot(1, 2 * w))),
        phase = (w) => -90 - (180 / PI) * (atan(w) + atan(2 * w)),
        wc = zero(mag, 0.01, 4);
      const status = K < 1.5 ? "稳定" : K === 1.5 ? "临界稳定" : "不稳定";
      const margin = "γ = " + fmt(180 + phase(wc)) + "°　h = " + fmt(-mag(wg)) + " dB";
      if (id === "05-nyquist") {
        // 保持复平面横纵坐标等比例，单位圆与曲线交点对应剪切频率。
        const scale = (W - 24 - 65) / 2.36;
        const bottom = 52 + scale * 1.27;
        H = bottom + 70;
        const { X, Y, curve } = frame(
          [65, 52, W - 24, bottom],
          [-2.15, 0.21, -0.85, 0.42],
          [-2, -1.5, -1, -0.5, 0],
          [-0.8, -0.6, -0.4, -0.2, 0, 0.2],
          "Re L",
          "Im L",
        );
        const point = (w) => {
          const a = -3 * w * w,
            b = w * (1 - 2 * w * w),
            q = K / (a * a + b * b);
          return [a * q, -b * q];
        };
        const z = (-2 * K) / 3;
        group("unit-circle", () => {
          curve(
            samples(180, (t) => {
              const a = ((-205 + 90 * t) * PI) / 180;
              return [cos(a), sin(a)];
            }),
            grey,
            "6 5",
            2,
          );
          label(X(-0.34), Y(-0.665), "|L| = 1", grey);
        });
        group("negative-ray", () => {
          line(X(-2.15), Y(0), X(-1), Y(0), red, 3);
          label(X(-1.17), Y(0.325), "−1", red);
          cross(X(-1), Y(0), red, 7);
        });
        group("response", () => {
          curve(samples(380, (t) => point(0.27 * 100 ** t)));
          // 在入图边缘内侧标出方向，避开单位圆交点及负实轴交点。
          const entry = zero((w) => Math.min(point(w)[0] + 1.94, point(w)[1] + 0.70), 0.1, wg);
          for (const w of [entry, 1.14]) {
            const pt = (w) => [X(point(w)[0]), Y(point(w)[1])];
            head(...pt(w - 0.025), ...pt(w), blue, 14);
          }
          const [cx, cy] = point(wc);
          line(X(0), Y(0), X(cx), Y(cy), teal, 1.6, "5 5");
          dot(X(z), Y(0), red, 7, true);
          dot(X(cx), Y(cy), teal, 4);
          if (K === 1.5) cross(X(-1), Y(0), red, 7);
          label(W - 24, 28, "K = " + fmt(K) + "　交点  " + fmt(z, 3), red, "end");
        });
        readout = "闭环" + status + "　" + margin;
      } else {
        H = 548;
        const xt = small ? [0.2, 0.4, 0.7, 1, 1.5] : [0.2, 0.3, 0.4, 0.5, 0.7, 1, 1.5];
        const A = frame(
          [62, 51, W - 22, 227],
          [0.18, 1.65, -28, 24],
          xt,
          [-20, -10, 0, 10, 20],
          "",
          "L  /  dB",
          true,
        );
        const B = frame(
          [62, 285, W - 22, 477],
          [0.18, 1.65, -225, -112],
          xt,
          [-210, -180, -150, -120],
          rad,
          "φ  /  °",
          true,
        );
        group("bode", () => {
          line(B.X(0.18), B.Y(-180), B.X(1.65), B.Y(-180), ink, 1.4);
          A.trace(mag);
          B.trace(phase);
          for (let [x, c] of [
            [wg, red],
            [wc, teal],
          ]) {
            line(A.X(x), 51, B.X(x), 477, c, 1.8, x === wg ? "3 5" : "8 4");
            for (let [p, f] of [
              [A, mag],
              [B, phase],
            ])
              dot(p.X(x), p.Y(f(x)), c, x === wg ? 7 : 4, x === wg);
          }
          // Mark the two signed gaps against their own references.
          function gap(P, x, y1, y2, c) {
            const a = P.Y(y1),
              b = P.Y(y2),
              u = P.X(x);
            if (abs(b - a) > 2) {
              line(u, a, u, b, c, 4);
              line(u - 6, a, u + 6, a, c, 2);
            }
          }
          gap(A, wg, 0, mag(wg), red);
          gap(B, wc, -180, phase(wc), teal);
          label(W - 22, 28, "h = " + fmt(-mag(wg)) + " dB", red, "end", font + 2);
          label(W - 22, 261, "γ = " + fmt(180 + phase(wc)) + "°", teal, "end", font + 2);
        });
        readout = "ωc = " + fmt(wc, 4) + " rad/s　ωg = " + fmt(wg, 4) + " rad/s　闭环" + status;
      }
    }
    if (id === "06-compensation") {
      H = 552;
      const p = v / 10,
        z = 1 / p,
        xt = [0.01, 0.1, 1, 10, 100];
      const A = frame(
        [62, 54, W - 44, 227],
        [0.01, 100, -43, 43],
        xt,
        [-40, -20, 0, 20, 40],
        "",
        "L  /  dB",
        true,
      );
      const B = frame(
        [62, 286, W - 44, 478],
        [0.01, 100, -86, 86],
        xt,
        [-75, -45, 0, 45, 75],
        rad,
        "φ  /  °",
        true,
      );
      const phi = (w) => ((atan(w / z) - atan(w / p)) * 180) / PI;
      group("response", () => {
        for (let a of [A, B]) {
          a.guide(z);
          a.guide(p);
        }
        for (let sign of [1, -1]) {
          const c = sign > 0 ? blue : red,
            d = sign > 0 ? "" : "8 6";
          A.trace((w) => sign * 20 * log10(hypot(1, w / z) / hypot(1, w / p)), c, d);
          B.trace((w) => sign * phi(w), c, d);
          dot(B.X(1), B.Y(sign * phi(1)), c, 4);
        }
        label(W - 142, 28, "超前", blue, "end");
        line(W - 220, 28, W - 193, 28, blue, 3);
        label(W - 44, 28, "滞后", red, "end");
        line(W - 122, 28, W - 95, 28, red, 3, "6 4");
        label(W - 44, 263, "±" + fmt(phi(1), 1) + "°", teal, "end");
      });
      readout = "转折频率 " + fmt(z, 3) + " 和 " + fmt(p, 1) + " rad/s　相角极值在 1 rad/s";
    }
    const svg =
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' +
      W +
      " " +
      H +
      '" width="' +
      W +
      '" height="' +
      H +
      '" role="img" font-family="Times New Roman, Songti SC, SimSun, serif"><title>' +
      titles[id] +
      '</title><rect width="100%" height="100%" fill="#fff"/>' +
      body +
      "</svg>";
    return { svg, readout };
  }

  const titles = {
    "02-feedback": "扰动作用下的负反馈系统",
    "02-mason": "题 2-15(c) 的信号流图",
    "03-step": "二阶系统单位阶跃响应与调节时间",
    "04-locus": "三阶系统的根轨迹和闭环极点",
    "05-bode": "题 5-8(2) 的对数幅频特性和相频特性",
    "05-resonance": "题 5-9(c) 不同阻尼比下的幅频特性与同一组渐近线",
    "05-reverse": "题 5-9(b) 的两个零分贝交点",
    "05-counting": "题 5-11 的正频率曲线局部",
    "05-nyquist": "题 5-12 的奈氏曲线与负实轴交点",
    "05-margins": "题 5-12 的伯德图和稳定裕度",
    "06-compensation": "互为倒数的超前与滞后网络",
  };
  const gain = {
    label: "开环增益 K",
    lo: 50,
    hi: 250,
    start: 100,
    step: 5,
    format: (x) => fmt(x / 100),
    stops: [
      [100, "1"],
      [150, "临界 1.5"],
      [200, "2"],
    ],
  };
  const controls = {
    "02-mason": {
      label: "通路与回路",
      start: 0,
      choices: [
        "全部支路",
        "前向通路 abcd",
        "前向通路 ed",
        "回路 af",
        "回路 bg",
        "回路 ch",
        "回路 efgh",
        "不接触回路 af 与 ch",
      ],
    },
    "03-step": {
      label: "阻尼比 ζ",
      lo: 20,
      hi: 90,
      start: 32,
      format: (x) => fmt(x === 32 ? sqrt(0.1) : x / 100, 3),
      stops: [
        [32, "原题"],
        [50, "0.5"],
        [70, "0.7"],
      ],
    },
    "04-locus": {
      label: "根轨迹增益 K*",
      lo: 0,
      hi: 112,
      start: 24,
      format: (x) => (x === 6 ? "6.065" : String(x)),
      stops: [
        [0, "起点"],
        [6, "分离点"],
        [84, "虚轴交点"],
      ],
    },
    "05-bode": {
      label: "频率 ω",
      lo: -200,
      hi: 100,
      start: -100,
      format: (x) => Number((10 ** (x / 100)).toPrecision(3)) + " rad/s",
      stops: [
        [-100, "0.1"],
        [0, "1"],
        [100, "10"],
      ],
    },
    "05-resonance": {
      label: "阻尼比 ζ",
      lo: 2,
      hi: 50,
      start: 5,
      format: (x) => fmt(x / 100),
      stops: [
        [5, "原题"],
        [10, "0.10"],
        [30, "0.30"],
      ],
    },
    "05-nyquist": gain,
    "05-margins": gain,
    "06-compensation": {
      label: "高转折频率",
      lo: 12,
      hi: 100,
      start: 50,
      format: (x) => fmt(x / 10, 1) + " rad/s",
      stops: [
        [20, "2"],
        [50, "原题"],
        [90, "9"],
      ],
    },
  };
  if (typeof document === "undefined") {
    const fs = require("node:fs"),
      path = require("node:path");
    for (const id in titles) {
      const { svg, readout } = draw(id, controls[id]?.start);
      fs.writeFileSync(path.join(__dirname, "imgs", id + ".svg"), svg + "\n");
      console.log(id, readout);
    }
    return;
  }
  const figures = [];
  const node = (tag, cls, text = "") => {
    const e = document.createElement(tag);
    e.className = cls;
    e.textContent = text;
    return e;
  };
  for (const fig of document.querySelectorAll("figure[data-control]")) {
    const id = fig.dataset.control,
      config = controls[id],
      original = fig.querySelector("img");
    if (!original || !titles[id] || (!config && id !== "05-counting")) continue;
    const wrap = node("div", "ac-live"),
      plot = node("div", "ac-plot");
    wrap.append(plot);
    const input = node(config?.choices ? "select" : "input", "ac-input"),
      value = node("span", "ac-number"),
      result = node("output", "ac-result");
    let current = config?.start;
    function update(v) {
      current = v;
      const { svg, readout } = draw(id, v, fig.clientWidth < 520);
      plot.innerHTML = svg;
      if (!config) return;
      input.value = String(v);
      result.textContent = readout;
      if (config.format) {
        value.textContent = config.format(v);
        input.setAttribute("aria-valuetext", value.textContent);
      }
    }
    function change(n) {
      for (const f of figures) if (f.id === id || (config === gain && f.config === gain)) f.update(n);
    }
    if (config) {
      const row = node("div", "ac-line"),
        label = node("label", "ac-param", config.label);
      input.id = "input-" + id;
      label.htmlFor = input.id;
      result.htmlFor.add(input.id);
      row.append(label, input);
      if (config.choices) {
        config.choices.forEach((t, i) => input.add(new Option(t, i)));
      } else {
        input.type = "range";
        input.min = config.lo;
        input.max = config.hi;
        input.step = config.step || 1;
        row.append(value);
      }
      wrap.append(row);
      if (config.stops) {
        const stops = node("div", "ac-stops");
        for (const [n, t] of config.stops) {
          const b = node("button", "ac-stop", t);
          b.type = "button";
          b.setAttribute("aria-label", config.label + "，" + t + "，" + config.format(n));
          b.addEventListener("click", () => change(n));
          stops.append(b);
        }
        wrap.append(stops);
      }
      input.addEventListener("input", () => change(Number(input.value)));
      wrap.append(result);
    }
    update(current);
    const fallback = original.closest("a") || original;
    fallback.classList.add("ac-original");
    fallback.after(wrap);
    figures.push({ id, config, update });
    if (typeof ResizeObserver !== "undefined") {
      let narrow = fig.clientWidth < 520;
      new ResizeObserver(() => {
        const next = fig.clientWidth < 520;
        if (narrow !== next) {
          narrow = next;
          update(current);
        }
      }).observe(fig);
    }
  }
})();
