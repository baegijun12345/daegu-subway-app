
Line1 = [
    "설화명곡", "화원", "대곡", "진천", "월배", "상인", "월촌", "송현",
    "서부정류장", "대명", "안지랑", "현충로", "영대병원", "교대", "명덕",
    "반월당", "중앙로", "대구역", "칠성시장", "신천", "동대구역", "큰고개",
    "아양교", "동촌", "해안", "방촌", "용계", "율하", "신기", "반야월",
    "각산", "안심", "하양",
]

line2 = [
    "문양", "다사", "대실", "강창", "계명대", "성서산업단지", "이곡",
    "용산", "죽전", "감삼", "두류", "내당", "반고개", "청라언덕",
    "반월당", "경대병원", "대구은행", "범어", "수성구청", "만촌", "담티",
    "연호", "수성알파시티", "고산", "신매", "사월", "정평", "임당", "영남대",
]

line3 = [
    "칠곡경대병원", "학정", "팔거", "동천", "칠곡운암", "구암", "태전",
    "매천", "매천시장", "팔달", "공단", "만평", "팔달시장", "원대",
    "북구청", "달성공원", "서문시장", "청라언덕", "남산", "명덕",
    "건들바위", "대봉교", "수성시장", "수성구민운동장", "어린이세상",
    "황금", "수성못", "지산", "범물", "용지",
]

all_lines = [Line1, line2, line3]


def get_part(stations, a, b):
    i = stations.index(a)
    j = stations.index(b)

    if i <= j:
        return stations[i:j + 1]

    part = stations[j:i + 1]
    part.reverse()
    return part


def join_parts(parts):
    result = parts[0]

    for p in parts[1:]:
        result = result + p[1:]

    return result


def get_lines(station):
    found = []

    for line in all_lines:
        if station in line:
            found.append(line)

    return found


def shortest_path(start, end):
    start_lines = get_lines(start)
    end_lines = get_lines(end)

    if not start_lines or not end_lines:
        return None

    if start == end:
        return [start]

    candidates = []

    # 환승하지 않는 경우
    for l1 in start_lines:
        if l1 in end_lines:
            candidates.append(get_part(l1, start, end))

    # 환승 1회
    for l1 in start_lines:
        for l2 in end_lines:
            if l1 != l2:
                for st in l1:
                    if st in l2:
                        p1 = get_part(l1, start, st)
                        p2 = get_part(l2, st, end)

                        candidates.append(
                            join_parts([p1, p2])
                        )

    # 환승 2회
    for l1 in start_lines:
        for l2 in all_lines:
            if l2 == l1:
                continue

            for st1 in l1:
                if st1 in l2:
                    for l3 in end_lines:
                        if l3 != l2:
                            for st2 in l2:
                                if st2 in l3:
                                    p1 = get_part(l1, start, st1)
                                    p2 = get_part(l2, st1, st2)
                                    p3 = get_part(l3, st2, end)

                                    candidates.append(
                                        join_parts([p1, p2, p3])
                                    )

    if not candidates:
        return None

    best = candidates[0]

    for c in candidates[1:]:
        if len(c) < len(best):
            best = c

    return best
