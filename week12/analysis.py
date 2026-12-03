import pandas as pd


def 정제(df):
    정제된_df = df.copy()

    # 점수가 비어 있는 행을 삭제한다.
    정제된_df = 정제된_df.dropna(subset=["점수"])
    print("점수 결측 행 삭제 후:", len(정제된_df))

    # 모든 열의 값이 같은 중복 행을 삭제한다.
    정제된_df = 정제된_df.drop_duplicates()
    print("중복 행 삭제 후:", len(정제된_df))

    # 반과 과목 값의 앞뒤 공백을 제거한다.
    정제된_df["반"] = 정제된_df["반"].str.strip()
    정제된_df["과목"] = 정제된_df["과목"].str.strip()
    print("공백 제거 후:", len(정제된_df))

    # 점수가 0 이상 100 이하인 행만 남긴다.
    정제된_df = 정제된_df[정제된_df["점수"].between(0, 100)]
    print("점수 범위 확인 후:", len(정제된_df))

    return 정제된_df


def 반별평균(df):
    # 반별 개수, 평균, 중앙값, 최댓값을 구해 소수 둘째 자리까지 표시한다.
    통계표 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print(통계표)

    return 통계표["mean"]


if __name__ == "__main__":
    df = pd.read_csv("scores_2026.csv", encoding="utf-8")
    정제된_df = 정제(df)

    # 과목이 수학인 행만 남긴다.
    수학_df = 정제된_df[정제된_df["과목"] == "수학"]
    print(len(수학_df))

    # 1반이면서 점수가 90점 이상인 행만 남긴다.
    반1_90점이상_df = 정제된_df[(정제된_df["반"] == "1반") & (정제된_df["점수"] >= 90)]

    # 반별 점수 평균을 구한다.
    반별_평균 = 정제된_df.groupby("반")["점수"].mean()
    print(반별_평균)

    # 과목과 반별 점수 평균을 구한다.
    과목_반별_평균 = 정제된_df.groupby(["과목", "반"])["점수"].mean()
    print(과목_반별_평균)

    반별_평균값 = 반별평균(정제된_df)
