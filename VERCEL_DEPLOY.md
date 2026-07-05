# Vercel 배포 방법

이 프로젝트는 Vercel 배포를 위해 아래 구조를 사용합니다.

| 경로 | 역할 |
| --- | --- |
| `index.html` | Vercel에서 `/`로 접속했을 때 표시되는 홈페이지 |
| `public/index.html` | 정적 웹 페이지 백업/호환용 파일 |
| `api/weather.py` | Open-Meteo API 호출과 Matplotlib 그래프 생성을 담당하는 Python Serverless Function |
| `requirements.txt` | Vercel이 설치할 Python 패키지 목록 |
| `vercel.json` | Vercel 함수 실행 설정 |
| `.vercelignore` | 배포에서 제외할 로컬 캐시/생성 파일 목록 |

## 1. Vercel CLI 설치

Vercel CLI가 없다면 설치합니다.

```bash
npm install -g vercel
```

## 2. 로컬에서 배포 미리보기 실행

프로젝트 폴더에서 실행합니다.

```bash
vercel dev
```

브라우저에서 표시된 로컬 주소로 접속합니다. 보통 아래 주소입니다.

```text
http://localhost:3000
```

## 3. Vercel에 배포

처음 배포할 때:

```bash
vercel
```

운영 배포:

```bash
vercel --prod
```

## 4. GitHub 연동 배포

Vercel 대시보드에서 GitHub 저장소를 연결해도 됩니다.

Vercel은 아래 파일을 자동으로 인식합니다.

- `index.html`
- `public/index.html`
- `api/weather.py`
- `requirements.txt`
- `vercel.json`

## 5. 동작 방식

1. 사용자가 웹 페이지에서 위치를 입력합니다.
2. 브라우저가 `/api/weather?location=Seoul` 형태로 API를 호출합니다.
3. `api/weather.py`가 Open-Meteo Geocoding API로 좌표를 찾습니다.
4. 기존 `open_meteo_today.py`의 `get_today_hourly_weather()` 함수로 오늘 날씨를 가져옵니다.
5. Matplotlib으로 시간별 기온 그래프를 PNG 이미지로 만들고 base64 문자열로 반환합니다.
6. `public/index.html`이 그래프와 날씨 표를 화면에 표시합니다.

## 참고

Vercel에서는 `python weather_web.py`처럼 장시간 실행되는 로컬 서버 방식이 아니라, `api/weather.py` 같은 서버리스 함수 방식으로 배포합니다. `weather_web.py`는 로컬 단독 실행용으로 유지해도 됩니다.
