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

이 글은 Chat Gpt가 작성함.
