# 서울과학기술대학교 편의점 입지 분석  
Campus Convenience Store Location Analysis at SeoulTech

**교내 편의점 4곳을 어디에 두면 가장 많은 건물에서 쉬는 시간 안에 편의점을 다녀올 수 있을까?** 이 프로젝트는 수요 건물 28개와 교내 후보지 10곳을 대상으로, 현재 배치와 최대 커버링 입지 모형(MCLP)의 최적 배치를 비교한다. 교외 편의점 2곳을 함께 이용할 수 있는 경우도 분석한다.

**Where should four on-campus convenience stores be located to serve the most buildings during a class break?** This project compares the current layout with optimal four-store layouts using the Maximal Covering Location Problem (MCLP). The study covers 28 demand buildings, 10 candidate sites, and a separate scenario in which two existing off-campus stores remain available.

## 거리와 우회계수 / Distance and the detour factor

수업 사이 쉬는 시간을 10분, 구매 시간을 2분으로 가정했다. 남은 8분을 왕복에 똑같이 배정하면 편도 보행 시간은 4분이다. 보행속도 65m/분을 적용한 **편도 보행거리 한도는 260m**다.

We assume a 10-minute break and 2 minutes for shopping. This leaves 4 minutes of walking each way. At 65 m/min, the **one-way walking budget is 260 m**.

**우회계수(detour factor)**는 같은 두 지점 사이에서 보행로를 따라가는 거리가 직선거리의 몇 배인지 나타낸다.

> **우회계수 = 보행망 최단거리 ÷ 같은 두 지점의 직선거리**  
> **Detour factor = shortest walking-route distance ÷ straight-line distance between the same endpoints**

예를 들어 우회계수가 **1.3**이면 직선거리 200m인 두 지점 사이의 보행거리를 260m로 추정한다. 이 관계에서 초기 분석의 **직선거리 기준 200m = 260m ÷ 1.3**이 나왔다. 보행망 분석에서는 지도에 표시한 보행로를 따라 거리를 직접 계산하고 **260m**를 기준으로 사용한다.

A factor of **1.3** means the walking route is estimated to be 30% longer than the straight line. The initial model therefore uses a **200 m straight-line radius** for a 260 m walking budget. The network model measures the route directly and applies the **260 m walking limit**.

### 캠퍼스에서 추정한 값 / Estimates from the campus network

각 건물–점포 쌍에서 보행거리가 가장 짧은 출입구를 고른 뒤, 직선거리 200m 주변의 경로를 살펴봤다. 어떤 점을 기준으로 직선거리를 재느냐에 따라 두 비율의 의미가 달라진다.

For each building–store pair, we selected the entrance giving the shortest walking route. The table compares two ways of estimating a ratio near the original 200 m threshold.

| 계산 방식 / Measure | 교내 분석 쌍 / On-campus pairs | 평균 / Mean | 중앙값 / Median |
|---|---:|---:|---:|
| **동일 끝점 우회계수** · 보행거리 ÷ 같은 출입구–점포 간 직선거리 / **Matched-endpoint detour factor** | 46 | **1.422** | **1.375** |
| **중심점 환산비** · 보행거리 ÷ 건물–후보지 중심점 간 직선거리 / **Centroid conversion ratio** | 43 | **1.270** | **1.255** |

각 행은 해당 방식의 직선거리가 **150~250m**인 쌍을 사용한다. 첫 번째 값은 보행로가 얼마나 우회하는지 나타낸다. 두 번째 값에는 출입구와 중심점의 위치 차이도 들어가므로, **중심점 거리로 보행거리를 추정할 때** 참고한다.

Each row includes pairs whose straight-line distance falls between **150 and 250 m** under that definition. The first ratio measures route detours. The second also reflects the offset between entrances and centroids and is used to convert centroid distances into approximate walking distances.

## 주요 결과 / Coverage results

건물은 기준거리 안에 이용 가능한 점포가 하나 이상 있으면 한 번만 집계한다. 아래 숫자는 **전체 28개 중 커버되는 건물 수**다. 교외 포함 시나리오에서는 교외 점포 2곳을 고정하고 교내 점포 4곳의 위치를 선택한다.

A building counts once if at least one available store is within the distance limit. Counts below are **buildings covered out of 28**. In the off-campus scenario, both outside stores stay open in addition to the four campus stores.

| 거리 기준 / Distance model | 교내 현재 / Current | 교내 최적 / Optimal | 교외 포함 현재 / Current + outside | 교외 포함 최적 / Optimal + outside |
|---|---:|---:|---:|---:|
| 중심점 직선거리 200m / 200 m between centroids | 22 | 26 | 23 | 26 |
| 출입구 기준 보행거리 260m / 260 m along the walking network | 24 | 25 | 25 | 26 |

예를 들어 교외 CU와 프론티어관의 **중심점 직선거리는 197.4m**이고, CU까지 가장 가까운 **프론티어관 2번 출입구의 보행거리는 251.3m**다. 두 모형 모두 이 건물을 커버한다고 판정한다.

For example, the off-campus CU is **197.4 m** from 프론티어관 by centroid distance. The shortest walking route is **251.3 m** via Entrance 2. Both models classify the building as covered.

## 파일 안내 / Repository files

| 파일 / File | 용도 / Purpose |
|---|---|
| `캠퍼스_편의점_MCLP.ipynb` | 초기 직선거리 모형, 우회계수 민감도, QGIS 보행망을 이용한 현재·최적 배치 비교 / Original straight-line model, detour-factor sensitivity, and walking-network optimization |
| `중심점_직선거리_MCLP.ipynb` | 중심점 위경도 추출, 직선거리·커버리지 행렬, 캠퍼스 자료 기반 우회계수 추정 / Centroid coordinates, distance and coverage matrices, and empirical detour-factor estimates |
| `캠퍼스_편의점_거리와_커버리지.xlsx` | 건물 목록과 8개 행렬을 모은 결과 파일. 첫 시트에서 거리 기준을 바꾸면 커버리지표가 갱신됨 / Consolidated building list and eight matrices with editable coverage limits |
| `team.xlsx` | 초기 분석에 사용한 건물·후보지 정보, 조사한 거리, 직선거리·커버리지 행렬 / Original input workbook with building and candidate data, sampled distances, and matrices |
| `campus.gpkg` | 보행로, 건물 출입구, 교내외 점포, 건물 외곽선과 중심점이 담긴 공간 데이터 / Spatial data for paths, entrances, store locations, building footprints, and centroids |
| `campus_walk.py` | 노트북에서 호출하는 QGIS 보행망 최단거리 계산 코드 / QGIS routing script called by the main notebook |
| `teampro_폴더용.qgz` | 같은 폴더의 `campus.gpkg`를 연결한 **지도 열람·편집용 QGIS 프로젝트** / **QGIS project to open for viewing or editing** alongside the GeoPackage |
| `teampro.qgz` · `teampro 중요.qgz` | 작업 과정에서 저장한 QGIS 프로젝트 파일 / Additional QGIS project files saved during development |

## 결과 확인과 실행 / Viewing and running the analysis

- **표만 확인하려면** 통합 엑셀 파일을 연다. **28×10**은 교내 후보지 10곳, **28×12**는 교외 CU와 세븐일레븐까지 포함한 행렬이다. 커버리지표에서 **초록색 1은 커버, 빨간색 0은 미커버**다.  
  **To review the results**, open the consolidated Excel workbook. The 28×10 matrices cover campus candidates; the 28×12 matrices also include the two off-campus stores. Green 1 means covered, and red 0 means uncovered.
- **분석을 다시 실행하려면** GitHub에서 **Code → Download ZIP**을 선택하고 압축을 푼다. Windows용 QGIS와 Jupyter가 설치된 PC에서 파일들을 같은 폴더에 둔 채 원하는 노트북을 열고 **Run All**을 누른다. 결과 CSV와 그래프는 `outputs/`에 저장된다.  
  **To reproduce the analysis**, download and extract the repository using **Code → Download ZIP**. Keep the files together, open either notebook in Jupyter on a Windows PC with QGIS Desktop installed, and select **Run All**. Generated CSV files and figures are saved under `outputs/`.


---------------------------------------------------------------------------------------------------------

# 캠퍼스 편의점 웹 지도 사용 설명서  
Campus Store Map User Guide

file is in docs folder.

이 지도에서는 서울과학기술대학교의 **편의점 배치에 따라 어느 건물이 커버되는지** 비교하고, **각 건물 출입구에서 편의점까지의 최단 보행 경로**를 확인할 수 있습니다. 웹 브라우저에서 열면 되며 QGIS를 설치할 필요가 없습니다.

Use this map to compare **which SeoulTech buildings are served by different store layouts** and trace **the shortest walking route from a building entrance to a store**. Open the map in a web browser. No QGIS installation is required.

## 한국어

### 1. 현재 배치와 최적 배치 비교하기

왼쪽 **거리 기준**과 **점포 배치**를 선택하면 지도 색상과 **커버 건물 수(`○○ / 28`)**가 함께 바뀝니다.

| 메뉴 | 선택 항목 | 의미 |
|---|---|---|
| 거리 기준 | **보행망 · 260 m** | 건물 출입구에서 선택된 편의점까지 보행로를 따라 260m 이내이면 커버 |
| 거리 기준 | **중심점 직선 · 200 m** | 건물 중심점에서 선택된 점포의 중심점까지 직선거리 200m 이내이면 커버 |
| 점포 배치 | **현재 교내 4곳** | 현재 운영 중인 교내 편의점 4곳의 커버 범위 |
| 점포 배치 | **최적 교내 4곳** | 교내 후보지 10곳 중 가장 많은 건물을 커버하는 4곳의 조합. 같은 최대치를 달성한 조합은 **공동 최적 배치**에서 전환 |
| 점포 배치 | **점포 한 곳 보기** | 선택한 점포 하나가 커버하는 건물만 표시 |

**교외 편의점 2곳 포함**을 체크하면 현재 또는 최적 배치에서 교외 CU와 세븐일레븐도 이용할 수 있는 경우를 확인할 수 있습니다. **초록색 건물은 커버**, **연한 붉은색 건물은 미커버**입니다. 여러 점포가 같은 건물을 커버해도 건물 수에는 한 번만 포함됩니다.

### 2. 건물에서 편의점까지 가는 길 보기

1. 지도에서 **출발할 건물**을 누르거나 왼쪽 **보행 경로 출발 건물** 목록에서 건물명을 선택합니다.
2. 선택한 배치에서 **보행거리가 가장 짧은 점포**까지의 경로가 **파란 선**으로 나타납니다. 왼쪽에서 **출입구 번호, 도착 점포, 거리(m)**를 확인합니다.
3. 다른 점포까지의 경로가 궁금하면 왼쪽 거리 목록에서 **점포 이름**을 누릅니다. 건물에 출입구가 여러 개면 목적지에 따라 출발 출입구도 달라질 수 있습니다.

**예시** — `보행망 · 260 m`와 `현재 교내 4곳`을 선택하고 **교외 편의점 2곳 포함**을 체크합니다. 출발 건물로 **프론티어관**을 선택한 뒤 점포 목록에서 **CU**를 누르면, **프론티어관 2번 출입구 → CU, 251.3m** 경로를 볼 수 있습니다.

### 3. 지도 숫자와 거리표 읽기

- **건물 이름 아래 숫자**는 선택된 점포 중 가장 가까운 곳까지의 **최단 보행거리**입니다. `중심점 직선 · 200 m`를 선택해도 숫자와 파란 경로는 계속 **보행거리**를 보여줍니다. 이때 **건물 색상**은 직선거리 200m를 기준으로 정해집니다.
- 지도 아래 **28개 건물 · 점포별 최단 보행거리표**를 펼치면 행에는 건물, 열에는 선택된 점포가 표시됩니다. **각 행에서 강조된 값**이 그 건물에서 가장 가까운 점포까지의 보행거리입니다.
- **지도 표시**에서 보행로·출입구·건물명·최단 보행거리를 켜거나 끌 수 있습니다. `＋`와 `−`로 확대·축소하고, 지도를 끌어 이동합니다. **전체 보기**를 누르면 캠퍼스 전체가 다시 보입니다.

## English

### 1. Compare current and optimal layouts

Use **거리 기준 (Distance criterion)** and **점포 배치 (Store layout)** in the left panel. The building colors and the **number of buildings covered out of 28** update together.

| Menu | Option shown on the map | What it shows |
|---|---|---|
| Distance criterion | **보행망 · 260 m** | A building is covered if an entrance is within a 260 m walk of a selected store. |
| Distance criterion | **중심점 직선 · 200 m** | A building is covered if its centroid is within 200 m of a selected store’s centroid in a straight line. |
| Store layout | **현재 교내 4곳** | Coverage provided by the four existing on-campus stores. |
| Store layout | **최적 교내 4곳** | The four-site combination covering the most buildings among ten campus candidates. Use **공동 최적 배치** to switch between equally optimal layouts. |
| Store layout | **점포 한 곳 보기** | Coverage provided by one selected store. |

Check **교외 편의점 2곳 포함 (Include two off-campus stores)** to include CU and 7-Eleven alongside the current or optimal campus layout. **Green buildings are covered; pale red buildings are uncovered.** A building served by several stores counts once.

### 2. Find a walking route

1. Click a **building** on the map or select its name under **보행 경로 출발 건물 (Starting building)**.
2. A **blue line** traces the shortest walking route to the nearest store in the selected layout. The left panel shows the **entrance number, destination, and distance in meters**.
3. To compare routes, click another **store name** in the distance list. For buildings with several entrances, the shortest route may start at a different entrance for each destination.

**Example** — Select `보행망 · 260 m` and `현재 교내 4곳`, then check **교외 편의점 2곳 포함**. Choose **프론티어관** as the starting building and click **CU** in the store list. The map shows a **251.3 m walk from Entrance 2 to CU**.

### 3. Read the distances and navigate the map

- The **number below each building name** is the shortest **walking distance** to any selected store. Under `중심점 직선 · 200 m`, the number and the blue route still show **walking distance**, while the **building color** reflects the 200 m straight-line criterion.
- Expand **28개 건물 · 점포별 최단 보행거리표 (Walking distances by building and store)** below the map. Rows represent buildings and columns represent selected stores. The **highlighted value in each row** is the shortest walk from that building to a selected store.
- Under **지도 표시 (Map layers)**, toggle walking paths, entrances, building names, or distance labels. Use `＋` and `−` to zoom, drag to pan, and select **전체 보기 (Full view)** to return to the campus overview.


이 글은 Chat Gpt가 작성함.
