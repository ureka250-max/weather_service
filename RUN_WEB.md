# 날씨 검색 웹 페이지 실행 방법

## 1. 필요한 패키지 설치

Matplotlib이 설치되어 있지 않다면 한 번만 설치합니다.

```bash
python -m pip install matplotlib
```

## 2. 웹 서버 실행

프로젝트 폴더에서 아래 명령을 실행합니다.

```bash
python weather_web.py
```

정상 실행되면 터미널에 아래와 비슷한 메시지가 표시됩니다.

```text
Weather web page running at http://127.0.0.1:8000
```

## 3. 웹 페이지 접속

브라우저에서 아래 주소로 접속합니다.

```text
http://127.0.0.1:8000
```

검색창에 `Seoul`, `Busan`, `Tokyo`처럼 위치 이름을 입력하면 Open-Meteo API로 오늘 날씨를 불러오고, 시간별 기온 그래프와 표를 표시합니다.

## 4. 다른 포트로 실행하기

8000번 포트가 이미 사용 중이면 다른 포트를 지정할 수 있습니다.

```bash
python weather_web.py --port 8080
```

이 경우 접속 주소는 아래처럼 바뀝니다.

```text
http://127.0.0.1:8080
```

## 5. 서버 종료

터미널에서 `Ctrl + C`를 누르면 서버가 종료됩니다.
