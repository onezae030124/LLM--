from langchain_core.tools import tool

from LLMmodel import PlayerProfile 

@tool
def calculate_ops(
    H: int,
    B2: int,
    B3: int,
    HR: int,
    BB: int,
    HBP: int,
    AB: int,
    SF: int
) -> PlayerProfile:
    """야수의 SLG(장타율)과 OBP(출루율)을 계산해 이 선수가 팀에 얼마나 기여를 하고 있는지를 평가하고, 
    스카우터로써 이 선수가 얼마나 필요한지, 팀에서 어떤 역할을 수행 할 지에 대해 알려줘야합니다. 

    Args:
        H: 안타 (총 안타 수)
        B2: 2루타
        B3: 3루타
        HR: 홈런
        BB: 볼넷
        HBP: 몸에 맞는 공
        AB: 타수
        SF: 희생플라이

    Returns:
        PlayerProfile: 계산된 OPS 수치와 선수의 평가 등급이 포함된 프로필
    """
    # 타석이나 타수가 없는 경우 방지
    if AB == 0 or (AB + BB + HBP + SF) == 0:
        return PlayerProfile(ops=0.0, rank="데이터 부족 (타석 없음)")

    # B1(단타) 계산
    B1 = H - B2 - B3 - HR

    # TB(루타수) 계산
    TB = B1 + (2 * B2) + (3 * B3) + (4 * HR)

    # OBP(출루율) 계산
    OBP = (H + BB + HBP) / (AB + BB + HBP + SF)

    # SLG(장타율) 계산
    SLG = TB / AB

    # OPS 계산
    OPS = OBP + SLG
    OPS_rounded = round(OPS, 3) # 소수점 3자리까지 반올림

    # 등급 판별
    if OPS_rounded > 1.000:
        rank_str = "MVP입니다!"
    elif OPS_rounded > 0.900:
        rank_str = "탁월함"
    elif OPS_rounded > 0.833:
        rank_str = "매우 좋음"
    elif OPS_rounded > 0.767:
        rank_str = "평균 이상"
    elif OPS_rounded > 0.700:
        rank_str = "평균"
    elif OPS_rounded > 0.633:
        rank_str = "평균 이하"
    elif OPS_rounded > 0.566:
        rank_str = "나쁨"
    else: 
        rank_str = "매우 나쁨"

    return PlayerProfile(
        ops=OPS_rounded,
        rank=rank_str
    )