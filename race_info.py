import requests

# 设定你要查询的赛季和分站
season = 2026
round_num = 8

# 拼接对应的 API URL（这里以正赛为例）
url = f"https://api.jolpi.ca/ergast/f1/{season}/{round_num}/results.json"

# 发送get请求
response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    # 解析并提取需要信息
    # 数据的核心内容都嵌套在 MRData -> RaceTable -> Races 这个层级中

    races = data.get("MRData", {}).get("RaceTable", {}).get("Races", [])

    if races:
        race_info = races[0]
        print(f"比赛名称：{race_info['season']} {race_info['raceName']}")

        # 遍历前三名车手
        print("前三名成绩：")

        for result in race_info['Results'][:3]:
            driver = result['Driver']
            position = result['position']
            name = f"{driver['givenName']} {driver['familyName']}"
            team = result['Constructor']['name']
            print(f"第 {position} 名：{name} ({team})")
    else:
        print("未找到比赛数据")
else:
    print(f"请求失败，状态码：{response.status_code}")