import streamlit as st
import pandas as pd
import itertools
import math
from google import genai

# ============================================================
# 1. 기본 설정
# ============================================================

st.set_page_config(
    page_title="너 이 생기부로 어디갈래?",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 너 이 생기부로 어디갈래?")


# ============================================================
# 2. 입학년도별 과목 목록
# ============================================================

subjects = {

    # --------------------------------------------------------
    # 2025년 입학생
    # --------------------------------------------------------
    2025: {
        1: {
            1: {
                "공통": [
                    "공통국어1",
                    "공통수학1",
                    "공통영어1",
                    "통합사회1",
                    "통합과학1",
                    "한국사1"
                ],
                "선택": []
            },

            2: {
                "공통": [
                    "공통국어2",
                    "공통수학2",
                    "공통영어2",
                    "통합사회2",
                    "통합과학2",
                    "한국사2"
                ],
                "선택": []
            }
        },

        2: {
            1: {
                "공통": [
                    "문학",
                    "대수",
                    "영어1",
                    "중국어"
                ],
                "선택": [
                    "물리학",
                    "화학",
                    "생명과학",
                    "지구과학",
                    "세계시민과 지리",
                    "세계사",
                    "사회와 문화",
                    "현대사회와 윤리"
                ]
            },

            2: {
                "공통": [
                    "화법과 언어",
                    "미적분1",
                    "영어2",
                    "중국어 회화"
                ],
                "선택": [
                    "독서 토론과 글쓰기",
                    "경제 수학",
                    "기하",
                    "역학과 에너지",
                    "물질과 에너지",
                    "세포와 물질대사",
                    "지구시스템과학",
                    "도시의 미래 탐구",
                    "동아시아 역사 기행",
                    "정치",
                    "경제",
                    "윤리와 사상"
                ]
            }
        },

        3: {
            1: {
                "공통": [
                    "독서와 작문",
                    "확률과 통계",
                    "영어 독해와 작문",
                    "인공지능 기초"
                ],
                "선택": [
                    "주제 탐구 독서",
                    "미적분2",
                    "미디어 영어",
                    "한국지리 탐구",
                    "법과 사회",
                    "국제 관계의 이해",
                    "인문학과 윤리",
                    "전자기와 양자",
                    "화학 반응의 세계",
                    "생물의 유전",
                    "행성우주과학"
                ]
            }
        }
    },


    # --------------------------------------------------------
    # 2026년 입학생
    # --------------------------------------------------------
    2026: {
        1: {
            1: {
                "공통": [
                    "공통국어1",
                    "공통수학1",
                    "공통영어1",
                    "통합사회1",
                    "통합과학1",
                    "한국사1",
                    "정보"
                ],
                "선택": []
            },

            2: {
                "공통": [
                    "공통국어2",
                    "공통수학2",
                    "공통영어2",
                    "통합사회2",
                    "통합과학2",
                    "한국사2",
                    "인공지능 기초"
                ],
                "선택": []
            }
        },

        2: {
            1: {
                "공통": [
                    "문학",
                    "대수",
                    "영어1",
                    "중국어"
                ],
                "선택": [
                    "물리학",
                    "화학",
                    "생명과학",
                    "지구과학",
                    "세계시민과 지리",
                    "세계사",
                    "사회와 문화",
                    "현대사회와 윤리"
                ]
            },

            2: {
                "공통": [
                    "화법과 언어",
                    "미적분1",
                    "영어2",
                    "중국어 회화"
                ],
                "선택": [
                    "독서 토론과 글쓰기",
                    "경제 수학",
                    "기하",
                    "역학과 에너지",
                    "물질과 에너지",
                    "세포와 물질대사",
                    "지구시스템과학",
                    "도시의 미래 탐구",
                    "동아시아 역사 기행",
                    "정치",
                    "경제",
                    "윤리와 사상"
                ]
            }
        },

        3: {
            1: {
                "공통": [
                    "독서와 작문",
                    "확률과 통계",
                    "영어 독해와 작문"
                ],
                "선택": [
                    "주제 탐구 독서",
                    "미적분2",
                    "미디어 영어",
                    "한국지리 탐구",
                    "법과 사회",
                    "국제 관계의 이해",
                    "인문학과 윤리",
                    "전자기와 양자",
                    "화학 반응의 세계",
                    "생물의 유전",
                    "행성우주과학"
                ]
            }
        }
    }
}


# ============================================================
# 3. 입학년도별 선택과목 수
# ============================================================

selection_rules = {

    2025: {
        1: {
            1: 0,
            2: 0
        },
        2: {
            1: 3,
            2: 4
        },
        3: {
            1: 3
        }
    },

    2026: {
        1: {
            1: 0,
            2: 0
        },
        2: {
            1: 3,
            2: 4
        },
        3: {
            1: 3
        }
    }
}


# ============================================================
# 4. 과목별 수강자 수 저장
# ============================================================

student_counts = {

    2025: {
        "1학년 1학기": {
            "공통국어1": 164,
            "공통수학1": 164,
            "공통영어1": 164,
            "통합사회1": 164,
            "통합과학1": 164,
            "한국사1": 164
        },

        "1학년 2학기": {
            "공통국어2": 159,
            "공통수학2": 159,
            "공통영어2": 159,
            "통합사회2": 159,
            "통합과학2": 159,
            "한국사2": 159
        },

        "2학년 1학기": {
            "문학": 157,
            "대수": 157,
            "영어1": 157,
            "중국어": 157,
            "세계시민과 지리": 50,
            "세계사": 44,
            "사회와 문화": 75,
            "현대사회와 윤리": 59,
            "물리학": 68,
            "화학": 79,
            "생명과학": 44,
            "지구과학": 52
        },
        
        "2학년 2학기": {
            "화법과 언어": 154,
            "미적분1": 154,
            "영어2": 154,
            "중국어 회화": 154,
            "독서 토론과 글쓰기": 55,
            "기하": 70,
            "경제 수학": 29,
            "도시의 미래 탐구": 44,
            "동아시아 역사 기행": 28,
            "정치": 45,
            "경제": 51,
            "윤리와 사상": 58,
            "역학과 에너지": 66,
            "물질과 에너지": 78,
            "세포와 물질대사": 45,
            "지구시스템과학": 47
        },
        
        "3학년 1학기": {}
    },

    2026: {
        "1학년 1학기": {
            "공통국어1": 161,
            "공통수학1": 161,
            "공통영어1": 161,
            "통합사회1": 161,
            "통합과학1": 161,
            "한국사1": 161,
            "정보": 161
        },
        
        "1학년 2학기": {
            "공통국어2": 158,
            "공통수학2": 158,
            "공통영어2": 158,
            "통합사회2": 158,
            "통합과학2": 158,
            "한국사2": 158,
            "인공지능 기초": 158
        },
        
        "2학년 1학기": {},
        "2학년 2학기": {},
        "3학년 1학기": {}
    }
}


# ============================================================
# 5. 뒤로가기 기능
# ============================================================

def go_back():

    previous_steps = {
        1: 0,
        2: 1,
        3: 2,
        4: 3,
        5: 4,
        10: 0,
        11: 10,
        15: 10
    }

    current_step = st.session_state.step

    st.session_state.step = previous_steps.get(
        current_step,
        0
    )

    st.rerun()


# ============================================================
# 6. 등급 계산 함수
# ============================================================

def grade9(rank, total):

    percent = rank / total * 100

    if percent <= 4:
        return 1
    elif percent <= 11:
        return 2
    elif percent <= 23:
        return 3
    elif percent <= 40:
        return 4
    elif percent <= 60:
        return 5
    elif percent <= 77:
        return 6
    elif percent <= 89:
        return 7
    elif percent <= 96:
        return 8
    else:
        return 9


def grade5(rank, total):

    percent = rank / total * 100

    if percent <= 10:
        return 1
    elif percent <= 34:
        return 2
    elif percent <= 66:
        return 3
    elif percent <= 90:
        return 4
    else:
        return 5


# ============================================================
# 7. 목표 등급 관련 함수
# ============================================================

def find_rank_for_grade(total_students, target_grade):

    for rank in range(total_students, 0, -1):

        if grade5(rank, total_students) == target_grade:
            return rank

    return None


def required_rank_change(row, target_grade):

    current_rank = int(row["등수"])
    total_students = int(row["수강자수"])

    target_rank = find_rank_for_grade(
        total_students,
        target_grade
    )

    if target_rank is None:
        return float("inf")

    change = current_rank - target_rank

    return max(0, change)


# ============================================================
# 8. Session State 초기화
# ============================================================

if "step" not in st.session_state:
    st.session_state.step = 0

if "analysis_type" not in st.session_state:
    st.session_state.analysis_type = None

if "analysis_level" not in st.session_state:
    st.session_state.analysis_level = None


# ============================================================
# Step 0: 메인 화면
# ============================================================

if st.session_state.step == 0:

    st.subheader("원하는 기능을 선택하세요")

    menu1, menu2 = st.columns(2)

    with menu1:

        if st.button(
            "📈 성적 계산",
            use_container_width=True
        ):

            st.session_state.analysis_type = "grade"
            st.session_state.step = 1

            st.rerun()

    with menu2:

        if st.button(
            "📚 생기부 분석",
            use_container_width=True
        ):

            st.session_state.analysis_type = "school_record"
            st.session_state.step = 10

            st.rerun()


# ============================================================
# Step 1: 입학년도, 학년 및 학기 선택
# ============================================================

elif st.session_state.step == 1:

    st.header("1️⃣ 입학년도 및 학년 선택")

    entrance_year = st.selectbox(
        "입학년도 선택",
        [2025, 2026]
    )

    grade = st.selectbox(
        "학년 선택",
        [1, 2, 3]
    )

    semester = st.selectbox(
        "학기 선택",
        [1, 2]
    )

    # 현재 운영 가능한 학년 확인
    available_grades = {
        2025: [1, 2],
        2026: [1]
    }

    if st.button("다음"):

        if grade not in available_grades[entrance_year]:

            st.warning(
                f"{entrance_year}년 입학생의 {grade}학년 교육과정은 아직 지원하지 않습니다."
            )

        else:

            st.session_state.entrance_year = entrance_year
            st.session_state.grade = grade
            st.session_state.semester = semester

            st.session_state.step = 2

            st.rerun()

    if st.button("⬅️ 뒤로가기"):
        go_back()

# ============================================================
# Step 2: 과목 선택
# ============================================================

elif st.session_state.step == 2:

    entrance_year = st.session_state.entrance_year
    grade = st.session_state.grade
    semester = st.session_state.semester

    year_subjects = subjects[entrance_year][grade][semester]

    max_subjects = selection_rules[entrance_year][grade][semester]

    st.header(
        f"2️⃣ {entrance_year}년 입학생 - {grade}학년 {semester}학기 과목 선택"
    )

    st.write(f"선택 과목 수: {max_subjects}개")

    st.subheader("📌 공통과목")

    for subject in year_subjects["공통"]:
        st.write(f"- {subject}")

    selected_subjects = []

    if max_subjects > 0:

        st.subheader("📌 선택과목")

        st.caption(
            f"선택과목을 정확히 {max_subjects}개 선택해주세요."
        )

        selected_subjects = st.multiselect(
            "선택과목 선택",
            year_subjects["선택"],
            key=f"select_{entrance_year}_{grade}_{semester}"
        )

    if st.button("다음"):

        if len(selected_subjects) != max_subjects:

            st.warning(
                f"선택과목을 정확히 {max_subjects}개 선택해주세요."
            )

        else:

            st.session_state.selected_subjects = selected_subjects

            if "grade_df" in st.session_state:
                del st.session_state.grade_df

            editor_key = f"grade_editor_{entrance_year}_{grade}_{semester}"

            if editor_key in st.session_state:
                del st.session_state[editor_key]

            st.session_state.step = 3

            st.rerun()

    if st.button("⬅️ 뒤로가기"):
        go_back()


# ============================================================
# Step 3: 성적 입력
# ============================================================

elif st.session_state.step == 3:

    entrance_year = st.session_state.entrance_year
    grade = st.session_state.grade
    semester = st.session_state.semester

    selected_subjects = st.session_state.selected_subjects

    year_subjects = subjects[entrance_year][grade][semester]

    all_subjects = (
        year_subjects["공통"] + selected_subjects
    )

    semester_name = f"{grade}학년 {semester}학기"

    count_data = student_counts[entrance_year].get(
        semester_name,
        {}
    )

    st.header("3️⃣ 과목별 성적 입력")

    st.caption(
        "수강자 수는 저장된 정보를 불러옵니다. 등수만 입력해주세요."
    )

    # 수강자 수가 등록되지 않은 과목 확인

    missing_subjects = [
        subject
        for subject in all_subjects
        if subject not in count_data or count_data[subject] <= 0
    ]

    if missing_subjects:

        st.error(
            "다음 과목의 수강자 수가 등록되지 않았습니다."
        )

        for subject in missing_subjects:
            st.write(f"- {subject}")

        st.info(
            "student_counts에 해당 과목의 수강자 수를 입력해야 합니다."
        )

        if st.button("⬅️ 뒤로가기"):
            go_back()

        st.stop()

    # 데이터프레임 초기화

    if "grade_df" not in st.session_state:

        st.session_state.grade_df = pd.DataFrame(
            {
                "과목": all_subjects,

                "수강자수": [
                    count_data[subject]
                    for subject in all_subjects
                ],

                "등수": [1] * len(all_subjects)
            }
        )

    editor_key = f"grade_editor_{entrance_year}_{grade}_{semester}"

    edited_df = st.data_editor(
        st.session_state.grade_df,
        use_container_width=True,
        key=editor_key,
        disabled=["과목", "수강자수"],
        column_config={
            "과목": st.column_config.TextColumn(
                "과목"
            ),

            "수강자수": st.column_config.NumberColumn(
                "수강자 수"
            ),

            "등수": st.column_config.NumberColumn(
                "등수",
                min_value=1,
                step=1
            )
        }
    )

    if st.button("등급 계산"):

        if edited_df["등수"].isna().any():

            st.error("등수를 모두 입력해주세요.")

        elif (edited_df["등수"] <= 0).any():

            st.error("등수를 바르게 입력하세요.")

        elif (edited_df["등수"] > edited_df["수강자수"]).any():

            st.error("등수가 수강자 수보다 클 수 없습니다.")

        else:

            st.session_state.grade_df = edited_df.copy()

            st.session_state.step = 4

            st.rerun()

    if st.button("⬅️ 뒤로가기"):
        go_back()


# ============================================================
# Step 4: 등급 계산 결과
# ============================================================

elif st.session_state.step == 4:

    st.header("📊 등급 계산 결과")

    df = st.session_state.grade_df.copy()

    df["9등급"] = df.apply(
        lambda row: grade9(
            row["등수"],
            row["수강자수"]
        ),
        axis=1
    )

    df["5등급"] = df.apply(
        lambda row: grade5(
            row["등수"],
            row["수강자수"]
        ),
        axis=1
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    avg9 = round(df["9등급"].mean(), 2)
    avg5 = round(df["5등급"].mean(), 2)

    col1, col2 = st.columns(2)

    col1.metric(
        "9등급 시스템 평균",
        f"{avg9} 등급"
    )

    col2.metric(
        "5등급 시스템 평균",
        f"{avg5} 등급"
    )

    st.session_state.target_avg_5 = st.number_input(
        "🎯 목표 5등급 평균 설정",
        min_value=1.0,
        max_value=5.0,
        value=min(2.0, float(avg5)),
        step=0.1
    )

    st.session_state.df = df

    if st.button("목표 달성 분석 보기"):

        st.session_state.step = 5

        st.rerun()

    if st.button("⬅️ 뒤로가기"):
        go_back()


# ============================================================
# Step 5: 목표 성적 시뮬레이션
# ============================================================

elif st.session_state.step == 5:

    st.header("🎯 목표 성적 분석")

    df = st.session_state.df.copy()

    target_avg = st.session_state.target_avg_5

    current_avg = df["5등급"].mean()

    st.write(
        f"현재 5등급 평균: **{current_avg:.2f}** | "
        f"목표 5등급 평균: **{target_avg:.2f}**"
    )

    current_grades = df["5등급"].astype(int).tolist()

    possible_grades = [
        list(range(1, grade + 1))
        for grade in current_grades
    ]

    total_combinations = math.prod(
        len(grades)
        for grades in possible_grades
    )

    progress_bar = st.progress(0)

    status_text = st.empty()

    combinations = itertools.product(*possible_grades)

    best_combination = None

    best_total_change = float("inf")

    for count, combination in enumerate(
        combinations,
        start=1
    ):

        if count % 100 == 0 or count == total_combinations:

            progress_bar.progress(
                count / total_combinations
            )

        if sum(combination) / len(combination) <= target_avg:

            total_change = 0

            for i, target_grade in enumerate(combination):

                current_grade = current_grades[i]

                if target_grade < current_grade:

                    change = required_rank_change(
                        df.iloc[i],
                        target_grade
                    )

                    total_change += change

            if total_change < best_total_change:

                best_total_change = total_change

                best_combination = combination

    progress_bar.progress(1.0)

    status_text.success("✅ 시뮬레이션 분석 완료!")

    if best_combination is not None:

        result_df = df.copy()

        result_df["목표등급"] = list(best_combination)

        result_df["목표등수"] = result_df.apply(
            lambda row: find_rank_for_grade(
                int(row["수강자수"]),
                int(row["목표등급"])
            ),
            axis=1
        )

        result_df["필요한 등수 상승"] = (
            result_df["등수"] - result_df["목표등수"]
        ).clip(lower=0)

        st.subheader("📊 최적의 목표 등급 조합")

        st.dataframe(
            result_df[
                [
                    "과목",
                    "등수",
                    "수강자수",
                    "5등급",
                    "목표등급",
                    "목표등수",
                    "필요한 등수 상승"
                ]
            ],
            use_container_width=True
        )

        st.info(
            f"💡 목표 평균 **{target_avg:.2f}** 이하를 달성하려면 "
            f"최적 조합 기준으로 **총 약 {best_total_change}등**의 상승이 필요합니다."
        )

    else:

        st.error(
            "현재 성적에서 설정한 목표 평균을 달성할 수 있는 "
            "등급 조합을 찾지 못했습니다. "
            "(목표를 조금 더 완화해 보세요.)"
        )

    if st.button("⬅️ 이전 화면으로"):
        go_back()

    if st.button("처음으로 돌아가기"):

        st.session_state.step = 0

        st.rerun()


# ============================================================
# Step 10: 생기부 분석 난이도 선택
# ============================================================

elif st.session_state.step == 10:

    st.header("📚 생기부 분석 스타일 선택")

    level1, level2 = st.columns(2)

    with level1:

        if st.button(
            "🔥 매운맛 분석 (츤데레 입학사정관)",
            use_container_width=True
        ):

            st.session_state.analysis_level = "Hot"

            st.session_state.step = 11

            st.rerun()

    with level2:

        if st.button(
            "🍃 순한맛 분석 (친절한 멘토)",
            use_container_width=True
        ):

            st.session_state.analysis_level = "Normal"

            st.session_state.step = 15

            st.rerun()

    if st.button("⬅️ 뒤로가기"):
        go_back()


# ============================================================
# Step 11: 매운맛 생기부 분석
# ============================================================

elif st.session_state.step == 11:

    st.header("🔥 매운맛 생기부 분석")

    st.subheader("츤데레 밸런스 컨설턴트 v1.7")

    희망대학 = st.text_input(
        "🏫 희망하는 대학교를 입력하세요",
        key="hot_univ"
    )

    희망학과 = st.text_input(
        "💡 희망하는 학과를 입력하세요",
        key="hot_dept"
    )

    학생의_활동_경험 = st.text_area(
        "📚 생기부 활동 내용을 입력하세요",
        height=250,
        placeholder="활동 내용을 상세히 적어줄수록 정확도가 높아집니다.",
        key="hot_record"
    )

    분석_시작 = st.button(
        "🤖 매운맛 생기부 분석 시작"
    )

    if 분석_시작:

        if (
            not 희망대학
            or not 희망학과
            or not 학생의_활동_경험.strip()
        ):

            st.warning(
                "⚠️ 대학교, 학과, 생기부 활동을 모두 입력해주세요."
            )

        else:

            try:

                client = genai.Client(
                    api_key=st.secrets["GEMINI_API_KEY"]
                )

            except Exception:

                st.error(
                    "❌ API 키를 확인해주세요. "
                    "Streamlit Secrets에 GEMINI_API_KEY가 설정되어 있어야 합니다."
                )

                st.stop()

            prompt = f"""
너는 대한민국 최고의 대입 수시 학종(학생부종합전형) 전문 입학사정관이자,
학생을 진심으로 합격시키고 싶은 츤데레 멘토야.

나쁜 소재를 무작정 훌륭하다고 거짓말하는 '영혼 없는 칭찬'은 하지 마.
대신 "이 부분은 아쉽지만, 이렇게 바꾸면 대박이 난다"처럼
뼈 때리는 조언과 확실한 해결책을 동시에 줘.

[학생 정보]
- 희망 대학: {희망대학}
- 희망 학과: {희망학과}
- 학생의 활동 기록:
{학생의_활동_경험}

다음 4가지 섹션에 맞춰 마크다운 문법으로 리포트를 작성해줘.

### 1. 👀 {희망대학} 입학사정관의 시선
- 해당 대학이 공식적으로 공개한 인재상과 교육 목표를 바탕으로 분석해줘.
- 학생의 활동이 대학의 인재상 및 학과 특성과 얼마나 잘 연결되는지 평가해줘.
- 학생의 활동이 평범한 수준인지 눈에 띄는 수준인지 솔직하게 평가해줘.
- 칭찬할 부분과 아쉬운 한계점을 균형 있게 짚어줘.
- 공식 자료를 확인할 수 없다면 인재상을 임의로 만들어 내지 마.

### 2. ⚡ 팩트 폭행과 심화 돌파구
- 활동에서 입학사정관이 흥미롭게 볼 핵심 소재를 찾아줘.
- 탐구의 깊이나 구체성이 부족한 부분을 지적해줘.
- 부족한 부분을 보완할 후속 심화 탐구 주제 1가지를 제시해줘.
- 실제 존재하는 도서나 이론을 포함하고 연결 이유를 설명해줘.

### 3. 💪 생기부에 꼭 박아야 할 활동의 진짜 가치
- 생기부에 어필할 핵심 가치 키워드 2가지를 선정해줘.
- 각 키워드가 대학의 인재상 및 학과 역량과 어떻게 연결되는지 설명해줘.
- 해당 가치를 드러내기 위한 행동 지침을 알려줘.

### 4. 📝 학종 합격률을 높이는 세특 문구 추천
- 학생의 실제 활동과 탐구 과정을 바탕으로 세특 문구를 작성해줘.
- 고등학교 선생님이 참고할 수 있는 자연스럽고 완성도 높은 문장으로 작성해줘.
- 한 문단, 300자 내외로 작성해줘.
- 실제 수행하지 않은 활동이나 확인되지 않은 성과를 만들어 넣지 마.

전체적으로 솔직하고 날카로운 평가를 하되,
학생이 실제로 발전할 수 있는 구체적인 해결책을 제시해줘.
"""

            st.info(
                "🕵️ AI 입학사정관이 채찍과 당근을 들고 생기부를 분석하고 있습니다..."
            )

            response = None

            try:

                response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=prompt
                )

            except Exception as e:

                st.error(f"❌ 분석 실패: {e}")

                st.stop()

            if response is None or not response.text:

                st.error(
                    "❌ AI가 정상적인 분석 결과를 반환하지 않았습니다."
                )

                st.stop()

            분석_결과 = response.text

            st.subheader("📊 생기부 분석 리포트")

            st.markdown(분석_결과)

            파일명 = f"매운맛_분석_{희망대학}_{희망학과}.txt"

            st.download_button(
                label="📥 분석 결과 다운로드",
                data=분석_결과,
                file_name=파일명,
                mime="text/plain"
            )

    if st.button("⬅️ 뒤로가기"):
        go_back()


# ============================================================
# Step 15: 순한맛 생기부 분석
# ============================================================

elif st.session_state.step == 15:

    st.header("🍃 순한맛 생기부 분석")

    st.subheader("친절한 합격 멘토 v1.7")

    희망대학 = st.text_input(
        "🏫 희망하는 대학교를 입력하세요",
        key="mild_univ"
    )

    희망학과 = st.text_input(
        "💡 희망하는 학과를 입력하세요",
        key="mild_dept"
    )

    학생의_활동_경험 = st.text_area(
        "📚 입학사정관이 주목할 만한 활동을 입력하세요",
        height=250,
        placeholder="생기부 활동을 여러 줄로 입력해주세요.",
        key="mild_record"
    )

    분석_시작 = st.button(
        "🤖 순한맛 생기부 분석 시작"
    )

    if 분석_시작:

        if (
            not 희망대학
            or not 희망학과
            or not 학생의_활동_경험.strip()
        ):

            st.warning(
                "⚠️ 대학교, 학과, 생기부 활동을 모두 입력해주세요."
            )

        else:

            try:

                client = genai.Client(
                    api_key=st.secrets["GEMINI_API_KEY"]
                )

            except Exception:

                st.error(
                    "❌ API 키를 확인해주세요. "
                    "Streamlit Secrets에 GEMINI_API_KEY가 설정되어 있어야 합니다."
                )

                st.stop()

            prompt = f"""
너는 대한민국 최고의 대입 수시 학생부종합전형 전문 입학사정관이자,
학생의 가능성을 발견하고 성장을 돕는 친절한 입시 멘토야.

학생의 활동에서 강점을 찾아내고,
앞으로 더 발전할 수 있도록 구체적이고 따뜻한 조언을 제공해줘.

무조건적인 칭찬보다는 실제 활동에 근거한 객관적인 분석을 해줘.

[학생 정보]
- 희망 대학: {희망대학}
- 희망 학과: {희망학과}
- 학생의 활동 기록:
{학생의_활동_경험}

다음 4가지 섹션에 맞춰 분석 리포트를 작성해줘.

### 1. 🎯 {희망대학} {희망학과}가 중요하게 생각하는 인재상과 핵심 역량
- 해당 대학이 공식적으로 공개한 인재상과 교육 목표를 바탕으로 분석해줘.
- 희망 학과에서 중요하게 생각하는 역량 2가지를 선정하고 이유를 설명해줘.
- 학생의 활동이 대학의 인재상 및 학과 특성과 어떻게 연결되는지 설명해줘.
- 공식 자료를 확인할 수 없다면 인재상을 임의로 만들어 내지 마.

### 2. 💪 생기부 등재 시 핵심이 될 강점
- 입학사정관이 가장 흥미로워할 핵심 소재를 찾아줘.
- 활동을 통해 드러나는 학생의 강점과 역량을 구체적으로 설명해줘.
- 생기부에 기록될 때 강조하면 좋을 부분을 알려줘.

### 3. 📈 부족한 역량을 채우는 성장 방향 및 후속 탐구 추천
- 현재 활동에서 보완하면 좋을 부분을 설명해줘.
- 지적 호기심과 탐구 깊이를 발전시킬 수 있는 행동을 추천해줘.
- 활동과 연결되는 후속 탐구 주제 1가지와 추천 독서 또는 관련 이론을 제안해줘.
- 실제 존재하는 도서나 이론을 우선적으로 활용하고,
  확인되지 않은 자료를 만들어 내지 마.

### 4. 📝 세특 예시 문구
- 학생의 실제 활동과 탐구 과정을 바탕으로 세특 문구를 작성해줘.
- 고등학교 선생님이 참고할 수 있을 정도로 자연스럽고 매력적인 문장으로 작성해줘.
- 한 문단, 300자 내외로 작성해줘.
- 실제 수행하지 않은 활동이나 확인되지 않은 성과를 만들어 넣지 마.

전체적으로 친절하고 이해하기 쉬운 설명을 제공하며,
학생이 자신의 강점을 발견하고 앞으로 발전할 수 있도록
실천 가능한 조언을 해줘.
"""

            st.info(
                "🤖 AI 입학사정관이 생기부를 분석하고 있습니다. 잠시만 기다려주세요..."
            )

            response = None

            try:

                response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=prompt
                )

            except Exception as e:

                st.error(f"❌ 분석 실패: {e}")

                st.stop()

            if response is None or not response.text:

                st.error(
                    "❌ AI가 정상적인 분석 결과를 반환하지 않았습니다."
                )

                st.stop()

            분석_결과 = response.text

            st.subheader("📊 생기부 분석 리포트")

            st.markdown(분석_결과)

            파일명 = f"순한맛_분석_{희망대학}_{희망학과}.txt"

            st.download_button(
                label="📥 분석 결과 다운로드",
                data=분석_결과,
                file_name=파일명,
                mime="text/plain"
            )

    if st.button("⬅️ 뒤로가기"):
        go_back()
