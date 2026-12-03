import pandas as pd


def 정제(df):
    df = df.copy()
    print('시작:', len(df))
    # 실제 점수가 없는 행 삭제
    df = df.dropna(subset=['점수'])
    print('빈 칸 제거:', len(df))
    # 모든 열이 동일한 행 하나만 유지
    df = df.drop_duplicates().copy()
    print('중복 제거:', len(df))
    # 반과 과목의 앞뒤 공백 제거
    df['반'] = df['반'].str.strip()
    df['과목'] = df['과목'].str.strip()
    print('공백 제거:', len(df))
    # 정상 범위 밖의 점수 삭제
    df = df[df['점수'].between(0, 100)].copy()
    print('범위 밖 제거:', len(df))
    return df


def 반별평균(df):
    통계 = df.groupby('반')['점수'].agg(
        ['count', 'mean', 'median', 'max']).round(2)
    print(통계)
    return 통계['mean']


if __name__ == '__main__':
    원본 = pd.read_csv('scores_2026.csv', dtype={'학번': str})
    print('pandas:', pd.__version__)
    print('shape:', 원본.shape)
    print('빈 칸:', 원본['점수'].isna().sum())
    print('중복:', 원본.duplicated().sum())
    print('반:', 원본['반'].unique())
    print('과목:', 원본['과목'].unique())
    print(원본['점수'].describe())
    try:
        pd.read_csv('scores_2026_cp949.csv')
    except UnicodeDecodeError as e:
        print(type(e).__name__ + ':', e)
    cp = pd.read_csv('scores_2026_cp949.csv',
                     encoding='cp949', dtype={'학번': str})
    print('CP949 원본 일치:', cp.equals(원본))
    df = 정제(원본)
    print('반:', sorted(df['반'].unique()))
    print('과목:', sorted(df['과목'].unique()))
    수학 = df[df['과목'] == '수학']
    우수 = df[(df['반'] == '1반') & (df['점수'] >= 90)]
    print('수학 행 수:', len(수학))
    print('1반 90점 이상:', len(우수))
    print(df.groupby('반')['점수'].mean())
    print(df.groupby(['과목', '반'])['점수'].mean())
    반별평균(df)
    g = df.groupby('반')['점수']
    print('합계:', g.sum().sum(), df['점수'].sum())
    print('개수:', g.count().sum(), len(df))
    print('스팟 체크:', df[(df['반'] == '1반') &
          (df['과목'] == '수학')]['점수'].tolist())
    미니 = 정제(pd.read_csv('mini.csv', dtype={'학번': str}))
    반별평균(미니)
