#!/usr/bin/env bash
# Stop 钩子调用：提交 docs/ 和 mkdocs.yml 并推送 main。
# 发布由 .github/workflows/deploy.yml 在 GitHub 上完成，这里不需要 mkdocs。
cd "$(dirname "$0")/.." || exit 0

say() { printf '{"systemMessage": "%s"}\n' "$1"; }

if [ "$(git branch --show-current)" != "main" ]; then
  exit 0
fi

git add docs/ mkdocs.yml
if ! git diff --cached --quiet -- docs/ mkdocs.yml; then
  if ! git commit -q -m "auto: sync notes to GitHub Pages" -- docs/ mkdocs.yml >&2; then
    say "自动提交失败，笔记没有发布，请检查 git 状态。"
    exit 0
  fi
fi

# 上次没推上去的提交也在这里补推
[ "$(git rev-list --count origin/main..main)" = "0" ] && exit 0

for _ in 1 2 3; do
  if git push -q origin main >&2; then
    say "已推送，GitHub 正在自动部署，约几分钟后生效：https://WalkinDadHH.github.io/notes/"
    exit 0
  fi
  sleep 3
done
say "推送 GitHub 失败，改动已提交在本地但还没有上线，下次会话结束时会自动重试。"
