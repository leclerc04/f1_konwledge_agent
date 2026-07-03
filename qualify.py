import requests

def get_f1_qualify_data(season, round_num):
    """
    获取指定赛季和分站的F1排位赛数据，并包含q1，q2，q3的成绩信息。
    """

    # 拼接Jolpica-F1 API的URL
    url = f"https://api.jolpi.ca/ergast/f1/{season}/{round_num}/qualifying.json"

    print(f"正在获取 {season} 赛季第 {round_num} 站的排位赛数据...")
    print(f"请求URL: {url}")
    try:
        # 发送 http get 请求，设置10秒超时
        response = requests.get(url, timeout=10)
        # 如果状态码不是200左右，会主动抛出异常
        response.raise_for_status()

        data = response.json()
        races = data.get("MRData", {}).get("RaceTable", {}).get("Races", [])

        if not races:
            print("未找到排位赛数据")
            return None
        
        race_info = races[0]
        print(f"比赛名称：{race_info['season']} {race_info['raceName']} - 排位赛成绩")
        print("-"*80)

        # 打印表头，使用格式化字符串对齐
        # < 代表左对齐，后面的数字代表占位的字符宽度
        print(f"{'排名':<6}{'车手':<20}{'车队':<16}{'Q1':<12}{'Q2':<12}{'Q3':<12}")
        print("-"*80)

        # 提取并遍历排位赛具体结果
        qualifying_results = race_info.get('QualifyingResults', [])
        for result in qualifying_results:
            position = result.get('position', 'N/A')

            driver = result.get('Driver', {})
            driver_name = f"{driver.get('givenName', '')} {driver.get('familyName', '')}"

            constructor = result.get('Constructor', {}).get('name', 'N/A')

            q1_time = result.get('Q1', 'N/A')
            q2_time = result.get('Q2', 'N/A')
            q3_time = result.get('Q3', 'N/A')

            # 打印每位车手的排位赛成绩
            print(f"{position:<8}{driver_name:<20}{constructor:<20}{q1_time:<14}{q2_time:<14}{q3_time:<14}")
        print("-"*80)
        print("排位赛数据获取完成。")
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {e}")

if __name__ == "__main__":
    # 示例：获取2026赛季第8站的排位赛数据
    get_f1_qualify_data(2026, 8)