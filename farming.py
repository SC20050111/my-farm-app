def get_farming_advice(temp, humidity, ph):
    advice = []
    if temp > 30:
        advice.append("温度が高いので換気してください。")
    if ph < 6.0:
        advice.append("土壌が酸性です。pH調整を検討してください。")
    
    return advice if advice else ["現在の状態は良好です。"]

# テスト実行
print(get_farming_advice(32, 50, 5.5))
