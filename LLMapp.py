from LLMagents import get_baseball_scout_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
)


baseball_agent = get_baseball_scout_agent(model)

print(" 야구 선수 기록을 분석 중입니다...")

result = baseball_agent.invoke({
    "messages": [
        {
            "role": "user", 
            "content": "요즘 보고 있는 타자가 있어. 이번 시즌 안타 200개, 2루타 10개, 3루타 1개, 홈런 3개, 볼넷 25개, 몸에 맞는 공 2개, 타수 400, 희생플라이 2개야. 이 선수의 가치를 평가해주고 우리 팀에서 어떤 역할을 하면 좋을지 알려줘."
        }
    ]
})

print(" 스카우팅 리포트 완료!")
print("=" * 50)
print(result['messages'][-1].content)