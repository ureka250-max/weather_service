# 날씨 검색 웹 페이지

사용자가 위치를 입력하면 Open-Meteo API로 오늘 날씨를 불러오고, 시간별 기온을 Matplotlib 그래프로 시각화해서 웹 페이지에 보여주는 파이썬 프로젝트입니다.

## 구현 내용

- 위치 이름 입력
- Open-Meteo Geocoding API로 위치 좌표 검색
- 기존 `open_meteo_today.py`의 `get_today_hourly_weather()` 함수로 오늘 시간별 날씨 조회
- Matplotlib으로 시간별 기온 그래프 생성
- 웹 페이지에 그래프와 날씨 표 출력

## 파일 구성

| 파일 | 설명 |
| --- | --- |
| `open_meteo_today.py` | Open-Meteo API로 오늘 시간별 날씨를 가져오는 코드 |
| `plot_today_temperature.py` | 오늘 기온 그래프를 PNG 파일로 저장하는 코드 |
| `weather_web.py` | 위치 검색, 날씨 조회, 그래프 표시를 처리하는 웹 서버 |
| `index.html` | Vercel에서 `/`로 표시되는 홈페이지 |
| `public/index.html` | Vercel에서 표시되는 정적 웹 페이지 |
| `api/weather.py` | Vercel Python Serverless Function |
| `vercel.json` | Vercel 함수 실행 설정 |
| `requirements.txt` | Vercel이 설치할 Python 패키지 목록 |
| `RUN_WEB.md` | 웹 페이지 실행 방법 상세 문서 |
| `VERCEL_DEPLOY.md` | Vercel 배포 방법 문서 |
| `README.md` | 프로젝트 개요 문서 |

## 설치

Matplotlib이 필요합니다.

```bash
python -m pip install matplotlib
```

`open_meteo_today.py`는 파이썬 표준 라이브러리만 사용하므로 `requests`는 필요하지 않습니다.

## 실행 방법

프로젝트 폴더에서 아래 명령을 실행합니다.

```bash
python weather_web.py
```

실행 후 브라우저에서 아래 주소로 접속합니다.

```text
http://127.0.0.1:8000
```

검색창에 위치를 입력합니다.

예시:

```text
Seoul
Busan
Tokyo
New York
```

검색하면 오늘 시간별 기온 그래프와 날씨 표가 표시됩니다.

## 다른 포트로 실행

8000번 포트가 사용 중이면 다른 포트를 지정할 수 있습니다.

```bash
python weather_web.py --port 8080
```

이 경우 접속 주소는 아래와 같습니다.

```text
http://127.0.0.1:8080
```

## 서버 종료

터미널에서 실행 중인 경우:

```text
Ctrl + C
```

백그라운드 프로세스를 종료해야 하는 경우 PowerShell에서:

```powershell
Get-Process python
Stop-Process -Id <프로세스ID>
```

## 참고

`weather_web.py`는 Flask 같은 별도 웹 프레임워크 없이 파이썬 기본 `http.server`를 사용합니다. 날씨 데이터 조회는 기존에 만든 `open_meteo_today.py` 코드를 재사용합니다.

Vercel 배포 시에는 `weather_web.py`를 실행하지 않고, `public/index.html`과 `api/weather.py` 구조를 사용합니다. 자세한 내용은 `VERCEL_DEPLOY.md`를 확인하세요.
