from LLMagents import get_baseball_scout_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
)


baseball_agent = get_baseball_scout_agent(model)

B1=int(input('안타: '))

B2=int(input('2루타: '))

B3=int(input('3루타: '))

HR=int(input('홈런: '))

BB=int(input('볼넷: '))

HBP=int(input('몸에 맞는 공: '))

AB=int(input('타수: '))

SF=int(input('희생 플라이: '))

 
    

print(" 야구 선수 기록을 분석 중입니다...")



result = baseball_agent.invoke({
    "messages": [
        {
            "role": "user", 
            "content": f"요즘 보고 있는 타자가 있어. 이번 시즌 안타 {B1}개, 2루타 {B2}개, 3루타 {B3}개, 홈런 {HR}개, 볼넷 {BB}개, 몸에 맞는 공 {HBP}개, 타수 {AB}, 희생플라이 {SF}개야. 이 선수의 가치를 평가해주고 우리 팀에서 어떤 역할을 하면 좋을지 끊기지 않고 알려줘."
        }
    ]
})

print(" 스카우팅 리포트 완료!")
print("=" * 50)
print(result['messages'][-1].content)
