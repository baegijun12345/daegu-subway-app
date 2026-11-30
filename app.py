
import streamlit as st
from subway import all_lines, shortest_path


# 웹 페이지 기본 설정
st.set_page_config(
    page_title="대구 도시철도 길찾기",
    page_icon="🚇",
    layout="centered"
)

# 노선별 색상
colors = {
    1: "#D93F40",
    2: "#269B50",
    3: "#D9AD00"
}


# 두 역 사이의 노선 확인
def find_line(a, b):
    for number, line in enumerate(all_lines, start=1):
        if a in line and b in line:
            if abs(line.index(a) - line.index(b)) == 1:
                return number

    return None


# 전체 역 목록 생성
stations = sorted(set(
    station
    for line in all_lines
    for station in line
))


# 웹사이트 제목
st.title("🚇 대구 도시철도 길찾기")

st.write(
    "출발역과 도착역을 선택하면 "
    "최단 경로를 검색할 수 있습니다."
)

st.divider()


# 출발역, 도착역 선택
col1, col2 = st.columns(2)

with col1:
    start = st.selectbox(
        "출발역",
        stations,
        index=None,
        placeholder="출발역을 선택하세요"
    )

with col2:
    end = st.selectbox(
        "도착역",
        stations,
        index=None,
        placeholder="도착역을 선택하세요"
    )


# 검색 버튼
if st.button(
    "🔍 최단 경로 검색",
    type="primary",
    use_container_width=True
):

    if start is None or end is None:
        st.warning("출발역과 도착역을 선택해 주세요.")

    else:
        path = shortest_path(start, end)

        if not path:
            st.error("경로를 찾을 수 없습니다.")

        else:
            # 이동 구간별 노선 확인
            route_lines = []

            for i in range(len(path) - 1):
                route_lines.append(
                    find_line(path[i], path[i + 1])
                )

            # 환승역 검색
            transfers = []

            for i in range(1, len(route_lines)):
                if route_lines[i] != route_lines[i - 1]:
                    transfers.append(path[i])

            st.success("최단 경로를 찾았습니다!")

            st.subheader("검색 결과")

            c1, c2 = st.columns(2)

            c1.metric(
                "이동 역 수",
                f"{len(path) - 1}개"
            )

            c2.metric(
                "환승 횟수",
                f"{len(transfers)}회"
            )

            if transfers:
                st.info(
                    "환승역: " + ", ".join(transfers)
                )

            st.divider()

            st.subheader("상세 이동 경로")

            for i, station in enumerate(path):

                if i < len(route_lines):
                    line = route_lines[i]

                elif route_lines:
                    line = route_lines[-1]

                else:
                    line = None

                color = colors.get(line, "#888888")

                if i == 0:
                    label = "출발역"

                elif i == len(path) - 1:
                    label = "도착역"

                elif station in transfers:
                    label = f"환승 · {line}호선"

                else:
                    label = f"{line}호선"

                st.markdown(
                    f"""
                    <div style="
                        border-left: 5px solid {color};
                        padding: 12px 18px;
                        margin: 6px 0;
                        border-radius: 5px;
                        background: rgba(128,128,128,0.08);
                    ">
                        <strong>{station}</strong>
                        <span style="
                            float:right;
                            font-size:13px;
                            color:{color};
                        ">
                            {label}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if i < len(path) - 1:
                    st.markdown("&nbsp;&nbsp;↓")

            st.divider()

            st.write("**전체 경로**")
            st.write(" → ".join(path))


# 사이드바
with st.sidebar:
    st.header("노선 안내")

    st.markdown(":red[● 1호선]")
    st.markdown(":green[● 2호선]")
    st.markdown(":orange[● 3호선]")

    st.divider()

    st.write("대구 도시철도 최단 경로 검색 프로그램")

    st.caption(
        "이 프로그램은 이동 역 수를 기준으로 "
        "최단 경로를 계산합니다."
    )


# 하단 안내
st.divider()

st.caption(
    "실시간 열차 운행 정보 및 실제 소요 시간은 "
    "반영하지 않습니다."
)
