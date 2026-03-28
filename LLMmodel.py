from pydantic import BaseModel,Field

class PlayerProfile(BaseModel):
    ops: float = Field(description="타자의 출루율(OBP)과 장타율(SLG)을 합산한 수치")
    rank: str = Field(description="OPS 수치에 기반한 선수의 종합 평가 등급 (예: 'MVP입니다!', '탁월함', '평균' 등)")