# campus_conve_mclp
# 서울과학기술대학교 편의점 입지 분석  
Campus Convenience Store Location Analysis at SeoulTech

**교내 편의점 4곳을 어디에 배치하면 가장 많은 건물에서 쉬는 시간 안에 편의점을 다녀올 수 있을까?** 서울과학기술대학교의 수요 건물 28개를 대상으로, 현재 편의점 배치와 최대 커버링 입지 모형(MCLP)이 찾은 최적 배치를 비교했다.

**Where should four on-campus convenience stores be located so that students from as many buildings as possible can visit a store during a class break?** This project compares the current store locations at SeoulTech with optimal four-store layouts for 28 campus buildings using the Maximal Covering Location Problem (MCLP).

## 분석 기준 / How coverage is measured

- **시간 / Time.** 10분의 쉬는 시간 중 구매에 2분을 배정하고, 남은 8분을 왕복 보행에 나누었다. 편도 4분에 보행속도 65m/분을 적용해 **편도 보행 한도를 260m**로 설정했다.  
  We assumed a 10-minute break with 2 minutes for shopping and 4 minutes of walking each way. At 65 m/min, this gives a **one-way walking limit of 260 m**.
- **거리 / Distance.** 직선거리 모형은 우회계수 1.3을 가정해 기준을 200m로 설정했다. QGIS 모형은 직접 구축한 보행망에서 **각 출입구와 점포 사이의 최단경로**를 계산했다. 한 건물에 출입구가 여러 개면 해당 점포까지 가장 짧은 경로를 사용했다.  
  The straight-line model uses a 200 m threshold, obtained by dividing 260 m by an assumed detour factor of 1.3. The QGIS model calculates shortest paths along the mapped walking network. For each building–store pair, it uses the shortest route across that building’s mapped entrances.
- **목적 / Objective.** 선택된 점포 중 한 곳이라도 거리 기준 안에 있으면 그 건물을 한 번만 집계한다. 28개 건물에 동일한 가중치를 주고, 교내 점포 4곳이 커버하는 건물 수를 최대화했다.  
  A building counts once if at least one selected store is within the distance limit. All 28 buildings have equal weight, and the objective is to maximize the number covered by four on-campus stores.

## 주요 결과 / Results

| 분석 조건 / Scenario | 현재 배치 / Current | 최적 배치 / Optimal | 공동 최적 배치 수 / Optimal layouts |
|---|---:|---:|---:|
| 직선거리 200m · 후보 10곳 / Straight-line, 10 sites | 22/28 | 24/28 | 8 |
| 직선거리 200m · 후보 28곳 / Straight-line, 28 sites | 22/28 | 28/28 | 5 |
| 보행망 260m · 교내 후보 10곳 / Walking network, 10 campus sites | 24/28 | 25/28 | 4 |
| 보행망 260m · 교외 점포 2곳 포함 / Walking network, 10 campus sites + 2 fixed off-campus stores | 25/28 | **26/28** | 2 |

교외 점포 2곳을 계속 운영한다고 가정하면, **학생회관의 편의점을 무궁관으로 이전**하는 한 번의 변경으로 26개 건물을 커버할 수 있다. 나머지 세 점포는 서울테크노파크, 성림학사, 제2학생회관에 유지한다. 이 배치에서 260m를 초과하는 건물은 하이테크관과 다빈치관이다.

With both off-campus stores held fixed, relocating the store from 학생회관 to 무궁관 covers **26 of 28 buildings**. The other three campus stores remain at 서울테크노파크, 성림학사, and 제2학생회관. 하이테크관 and 다빈치관 remain beyond the 260 m walking limit.

## 파일 안내 / Files

| 파일 / File | 용도 / Purpose |
|---|---|
| `캠퍼스_편의점_MCLP.ipynb` | 전체 분석과 그래프를 담은 노트북 / Main analysis notebook with figures |
| `team.xlsx` | 건물·후보지 목록, 우회계수 조사 자료, 직선거리·커버리지 행렬 / Building and candidate lists, detour-factor sample, and straight-line distance and coverage matrices |
| `campus.gpkg` | 캠퍼스 보행로, 건물 출입구, 교내·외 점포 위치 / Walking paths, building entrances, and on- and off-campus store locations |
| `campus_walk.py` | 노트북에서 호출하는 QGIS 최단경로 계산 코드 / QGIS routing script called by the notebook |
| `teampro_폴더용.qgz` | 보행망과 출입구를 확인하거나 편집할 수 있는 QGIS 프로젝트 / QGIS project for viewing and editing the mapped network and entrances |

## 실행 방법 / How to run

1. GitHub에서 **Code → Download ZIP**을 선택한 뒤 압축을 풀고, 위 파일들을 같은 폴더에 둔다.  
   Download the repository using **Code → Download ZIP**, extract it, and keep the files listed above together.
2. **Windows용 QGIS와 Jupyter**가 설치된 PC에서 `캠퍼스_편의점_MCLP.ipynb`를 열고 **Run All**을 누른다. 첫 실행 시 필요한 Python 패키지를 설치하려면 인터넷 연결이 필요할 수 있다.  
   On a Windows PC with **QGIS Desktop and Jupyter** installed, open the notebook and select **Run All**. The first run may need an internet connection to install Python packages.
3. 실행 후 `outputs/walk_routes_.../`에서 거리표·커버리지 행렬·최적 배치 CSV를, `outputs/figures/`에서 그래프를 확인한다.  
   After the run, distance, coverage, and layout CSVs are available in `outputs/walk_routes_.../`. Figures are saved in `outputs/figures/`.
