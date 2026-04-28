from db import get_or_create_player, save_game_result, get_top_scores

# 1. Тест ретінде ойыншы ашамыз
p_id = get_or_create_player("Arman")
print(f"Player ID: {p_id}")

# 2. Оған нәтиже жазамыз
save_game_result(p_id, 150, 3)
print("Result saved!")

# 3. Лидербордты көреміз
top = get_top_scores()
print("Top Scores:", top)