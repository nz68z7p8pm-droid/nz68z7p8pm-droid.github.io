# 짙음 허브 — GitHub Pages 루트 인덱스

`https://nz68z7p8pm-droid.github.io/` (루트)에 놓이는 웜 에디토리얼 허브 페이지입니다.
지금까지 루트가 404여서 네이버 서치어드바이저·다음 사이트 검색 등록이 막혀 있던 자리를,
세 곳의 공간을 잇는 한 장짜리 인덱스로 채웁니다.

| 카드 | 연결 주소 | 내용 |
| --- | --- | --- |
| 짙음 아카이브 | `/ziteum-archive/` | 네이버 블로그 「짙음, 삶을 채우는 기록」 글 67편 목차·요약 |
| 2027 새해 떡국·복주머니 꾸미기 | `/mong-O-newyear-tteokguk/` | 몽오×또잉 꾸미기 미니앱 (2027 새해 시즌) |
| 연말 케이크 꾸미기 | `/mong-O-years-end_cake/` | 몽오×또잉 꾸미기 미니앱 (연말·새해 시즌) |

## 폴더 구성

| 파일 | 설명 |
| --- | --- |
| `index.html` | 루트 허브 페이지 (메타·OG·JSON-LD 포함, JS 없음) |
| `style.css` | 웜 에디토리얼 스타일시트 (모바일 반응형) |
| `assets/card-*.jpg` | 카드 썸네일 3장 (아카이브 대표 이미지 · 미니앱 미리보기) |
| `og-cover.png` · `apple-touch-icon.png` · `favicon.svg` | 대표 이미지(1200×630) · 아이콘 |
| `robots.txt` · `sitemap.xml` | 검색엔진 크롤링 규칙 · 사이트맵(루트 + 연결 3곳) |
| `404.html` | GitHub Pages 404 페이지 (세 곳으로 안내) |
| `.nojekyll` | Jekyll 처리 없이 정적 파일 그대로 서빙 |
| `tools/build_images.py` | 대표 이미지·아이콘·카드 썸네일 재생성 (Pillow) |
| `tools/qa_local.py` | 로컬 헤드리스 QA (1280/768/390 가로 넘침·이미지 로드) + `evidence/` 캡처 |
| `deploy.sh` | 레포 확인 → 커밋·푸시 → Pages 활성화 → 라이브 200 확인 |

## 배포 (레포 1회 생성 + 스크립트 1회)

레포 생성 권한은 Pickle의 GitHub 연결 토큰에 없어서(`createRepository` 403), 새 레포만 직접 만들어 주시면 됩니다.

1. <https://github.com/new> 에서
   - **Repository name**: `nz68z7p8pm-droid.github.io`
   - **Public** 선택, README·.gitignore·license는 추가하지 않음
   - **Create repository** 클릭
2. 그다음 아래 한 줄 실행:
   ```bash
   bash work/github-root-hub/deploy.sh
   ```
   푸시 → Pages 활성화 시도 → `https://nz68z7p8pm-droid.github.io/` 200 확인까지 자동으로 합니다.
   (API로 Pages가 안 켜지면 레포 `Settings → Pages → Source: Deploy from a branch → main / (root) → Save` 한 번만 눌러 주세요.)

## 검색엔진 소유 확인 (등록 시)

`index.html` `<head>` 안의 주석 블록에 자리만 만들어 두었습니다. 인증 코드를 받으면 주석을 풀고 값만 바꾸세요.

```html
<meta name="naver-site-verification" content="...">
<meta name="google-site-verification" content="...">
<meta name="msvalidate.01" content="...">
```

## 개인정보 점검

공개 페이지·메타·JSON-LD·사이트맵에 실명·전화번호·이메일·지역·학교 정보는 넣지 않았습니다.
표기는 활동명 `짙음` · `글내음` · `몽오` · `또잉`만 사용합니다.

- 카드 썸네일은 미니앱 공개 미리보기 이미지를 줄인 것으로, 그림 오른쪽 아래의 원본 크레딧(활동명)이 그대로 보입니다.

## 이미지 다시 만들기

```bash
python3 tools/build_images.py   # og-cover.png · apple-touch-icon.png · assets/card-*.jpg
python3 tools/qa_local.py       # 로컬 QA (Chromium 라이브러리는 LD_LIBRARY_PATH 필요)
```
