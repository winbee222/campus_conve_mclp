"""QGIS Python Console: exec(open(r'.../campus_walk.py', encoding='utf-8').read())

교내 보행거리 / Campus walking distances. Input layers use EPSG:5179.
The network is bidirectional. Distances start/end at the snapped points.
"""
import csv
import os
from datetime import datetime
from pathlib import Path

from qgis.analysis import (QgsGraphAnalyzer, QgsGraphBuilder,
                           QgsNetworkDistanceStrategy, QgsVectorLayerDirector)
from qgis.core import QgsApplication, QgsPointXY, QgsProject, QgsVectorLayer


BASE = Path(__file__).resolve().parent
DATA = BASE / "campus.gpkg"
OUTPUT = BASE / "outputs"
LIMIT_M = 260
# One micrometre in EPSG:5179 reconciles floating-point differences at shared vertices.
TOPOLOGY_TOLERANCE_M = 1e-6


def layer_for(project, name):
    matches = project.mapLayersByName(name)
    layer = matches[0] if len(matches) == 1 else QgsVectorLayer(
        f"{DATA}|layername={name}", name, "ogr")
    if not layer.isValid() or layer.crs().authid() != "EPSG:5179":
        raise ValueError(f"{name}: check layer and CRS (EPSG:5179).")
    return layer


def points(layer):
    records = []
    for f in layer.getFeatures():
        if f.geometry().isEmpty():
            raise ValueError(f"{layer.name()} fid={f.id()}: empty geometry")
        bid, name = int(f["building_id"]), str(f["building"]).strip()
        if bid == 6 and name == "테크노파크":
            name = "서울테크노파크"
        records.append((bid, name,
                        str(f["entrance_no"]), QgsPointXY(f.geometry().asPoint())))
    return sorted(records, key=lambda r: (r[0], r[2]))


def write_csv(folder, name, rows):
    with (folder / name).open("w", encoding="utf-8-sig", newline="") as stream:
        csv.writer(stream).writerows(rows)


def calculate(project):
    network = layer_for(project, "walkway")
    doors = points(layer_for(project, "entrance"))
    stores = points(layer_for(project, "store"))
    if not doors or not stores or len({s[0] for s in stores}) != len(stores):
        raise ValueError("Check entrance points and unique store building IDs.")
    # Include all 28 study buildings, even when a building has no surveyed door.
    names = dict(enumerate(("대학본부|다산관|창학관|혜성관|청운관|서울테크노파크|창조관|프론티어관|하이테크관|중앙도서관|중앙도서관 별관|학생회관|국제관|다빈치관|어의관|불암학사|KB학사|성림학사|수림학사|누리학사|100주년기념관|제2학생회관|상상관|아름관|대륙관|무궁관|미래관|테크노큐브").split("|"), 1))
    for bid, name, _, _ in doors + stores:
        if names.get(bid) != name:
            raise ValueError(f"Check building ID/name: {bid}, {name}")

    outside_layer = layer_for(project, "outside_con")
    outside = []
    for feature in outside_layer.getFeatures():
        if feature.geometry().isEmpty():
            raise ValueError(f"Empty outside store geometry: {feature.id()}")
        label = f"{feature['brand']} (FID {feature.id()})"
        outside.append((feature.id(), label, "", QgsPointXY(feature.geometry().asPoint())))
    all_sites = stores + outside
    director = QgsVectorLayerDirector(network, -1, "", "", "",
                                      QgsVectorLayerDirector.DirectionBoth)
    director.addStrategy(QgsNetworkDistanceStrategy())
    builder = QgsGraphBuilder(network.crs(), True, TOPOLOGY_TOLERANCE_M, "WGS84")
    locations = [r[3] for r in doors + all_sites]
    snapped = director.makeGraph(builder, locations)
    graph = builder.graph()
    vertices = [graph.findVertex(p) for p in snapped]
    if any(v < 0 for v in vertices):
        raise ValueError("A point could not be assigned to the walking network.")
    offsets = [p.distance(q) for p, q in zip(locations, snapped)]

    header = ["건물 ID / ID", "수요 건물 / Building"] + [s[1] for s in stores]
    distance_rows, cover_rows = [header], [header]
    detail = [["건물 ID", "건물", "출입구", "후보지", "경로거리(m)", "출입구 스냅거리(m)", "후보지 스냅거리(m)", "상태 / Status"]]
    by_pair = {}
    for j, (_, site, _, _) in enumerate(all_sites):
        origin = vertices[len(doors) + j]
        tree, costs = QgsGraphAnalyzer.dijkstra(graph, origin, 0)
        for i, (bid, building, door, _) in enumerate(doors):
            v = vertices[i]
            distance = None if v != origin and tree[v] == -1 else costs[v]
            by_pair.setdefault((bid, j), []).append(distance)
            detail.append([bid, building, door, site, distance, offsets[i],
                           offsets[len(doors) + j], "확인 필요 / No route" if distance is None else "OK"])

    outside_rows = [["교외 점포 / Store","건물 ID / ID","건물 / Building","최단거리(m) / Distance","커버 / Covered"]]
    for bid, building in names.items():
        drow, crow = [bid, building], [bid, building]
        for j in range(len(all_sites)):
            values = by_pair.get((bid, j), [])
            known = [d for d in values if d is not None]
            shortest = min(known) if known else None
            complete = bool(values) and len(known) == len(values)
            # A known short route proves coverage even if another door lacks a route.
            distance = shortest if complete else None
            if shortest is not None and shortest <= LIMIT_M:
                covered = 1
            else:
                covered = 0 if complete else None
            if j < len(stores):
                drow.append(distance)
                crow.append(covered)
            else:
                outside_rows.append([all_sites[j][1], bid, building, distance, covered])
        distance_rows.append(drow)
        cover_rows.append(crow)
    folder = OUTPUT / datetime.now().strftime("walk_routes_%Y%m%d_%H%M%S_%f")
    folder.mkdir(parents=True)
    write_csv(folder, "거리표_m.csv", distance_rows)
    write_csv(folder, "커버리지_260m.csv", cover_rows)
    write_csv(folder, "출입구별_경로.csv", detail)
    write_csv(folder, "교외_편의점.csv", outside_rows)
    print("Results:", folder)
    print("Doors / stores / no route / max snap (m):", len(doors), len(stores),
          sum(row[-1] != "OK" for row in detail[1:]), round(max(offsets), 2))


if QgsApplication.instance() is None:
    QgsApplication.setPrefixPath(os.environ["QGIS_PREFIX_PATH"], True)
    campus_app = QgsApplication([], False)
    campus_app.initQgis()
calculate(QgsProject.instance())
