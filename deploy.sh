#!/usr/bin/env bash
# 짙음 허브(루트 페이지) 배포 헬퍼
#   전제: GitHub에서 빈 공개 레포 `nz68z7p8pm-droid/nz68z7p8pm-droid.github.io`를 먼저 만든 뒤 실행
#        https://github.com/new  →  Repository name: nz68z7p8pm-droid.github.io  →  Public  →  Create repository
#   하는 일:
#     1) 레포 존재 확인 (없으면 1클릭 안내 후 종료)
#     2) main 브랜치로 커밋·푸시
#     3) GitHub Pages 활성화 시도 (실패해도 계속 → Settings → Pages 안내)
#     4) 라이브 URL(https://nz68z7p8pm-droid.github.io/) HTTP 200 확인 + 주요 파일 상태 점검
set -uo pipefail

REPO="nz68z7p8pm-droid/nz68z7p8pm-droid.github.io"
SITE="https://nz68z7p8pm-droid.github.io"
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE" || exit 1

echo "== 1. 레포 확인: $REPO =="
if ! gh api "repos/$REPO" --jq .name >/dev/null 2>&1; then
  echo "레포 $REPO 가 아직 없습니다."
  echo "① https://github.com/new 를 엽니다."
  echo "② Repository name 에  nz68z7p8pm-droid.github.io  를 입력합니다."
  echo "③ Public 을 고르고 README/.gitignore 없이  Create repository  를 누릅니다."
  echo "④ 그다음 이 스크립트를 다시 실행하면 푸시·Pages 확인까지 자동으로 진행합니다."
  exit 2
fi

echo "== 2. git 커밋·푸시 =="
if [ ! -d .git ]; then
  git init -q -b main
fi
# _ref (참고용 클론) 와 evidence (로컬 QA 캡처) 는 저장소에 올리지 않는다
cat > .gitignore <<'EOF'
_ref/
evidence/
__pycache__/
*.pyc
EOF
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="nz68z7p8pm-droid" -c user.email="nz68z7p8pm-droid@users.noreply.github.com" \
      commit -q -m "짙음 허브: GitHub Pages 루트 인덱스 (짙음 아카이브 · 몽오×또잉 꾸미기 미니앱)"
fi
git remote remove origin >/dev/null 2>&1 || true
git remote add origin "https://github.com/$REPO.git"
git push -u origin main || { echo "[실패] 푸시 실패 — 권한/네트워크를 확인하세요."; exit 3; }

echo "== 3. GitHub Pages 활성화 시도 =="
if gh api "repos/$REPO/pages" --jq .html_url >/dev/null 2>&1; then
  echo "Pages 이미 켜져 있음"
else
  printf '{"source":{"branch":"main","path":"/"}}' | gh api -X POST "repos/$REPO/pages" --input - >/dev/null 2>&1 \
    && echo "Pages 활성화 요청 성공" \
    || echo "[참고] API로 Pages를 켜지 못했습니다. 브라우저에서 https://github.com/$REPO/settings/pages → Source: Deploy from a branch → main / (root) → Save 한 번만 눌러 주세요."
fi

echo "== 4. 라이브 확인 (최대 5분) =="
code=000
for i in $(seq 1 30); do
  code=$(curl -s -o /dev/null -w "%{http_code}" -m 15 "$SITE/")
  echo "root: $code  (${i}/30)"
  [ "$code" = "200" ] && break
  sleep 10
done

echo "== 5. 주요 파일 상태 =="
for p in "" robots.txt sitemap.xml og-cover.png favicon.svg apple-touch-icon.png 404.html assets/card-archive.jpg assets/card-tteokguk.jpg assets/card-cake.jpg; do
  printf '  /%-28s -> %s\n' "$p" "$(curl -s -o /dev/null -w '%{http_code}' -m 15 "$SITE/$p")"
done
echo "== 연결된 공간 3곳 =="
for p in ziteum-archive/ mong-O-newyear-tteokguk/ mong-O-years-end_cake/; do
  printf '  /%-28s -> %s\n' "$p" "$(curl -s -o /dev/null -w '%{http_code}' -m 15 "$SITE/$p")"
done

[ "$code" = "200" ] && echo "완료: $SITE/ 가 열렸습니다." || echo "아직 404 — Pages 설정을 확인한 뒤 잠시 후 다시 확인하세요."
