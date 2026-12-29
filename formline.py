"""FormLine: simple football match predictions using a Poisson model."""
import csv
import math
import sys


def load_matches(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [(r["home"], r["away"], int(r["home_goals"]), int(r["away_goals"]))
                for r in csv.DictReader(f)]


def predict(matches, home, away):
    n = len(matches)
    avg_home = sum(m[2] for m in matches) / n
    avg_away = sum(m[3] for m in matches) / n
    hosted = [m for m in matches if m[0] == home]
    visited = [m for m in matches if m[1] == away]
    if not hosted or not visited:
        raise ValueError("Need past home games for the home team and away games for the away team.")

    # Expected goals = league average x attack strength x opponent's defensive weakness
    home_attack = sum(m[2] for m in hosted) / len(hosted) / avg_home
    home_defence = sum(m[3] for m in hosted) / len(hosted) / avg_away
    away_attack = sum(m[3] for m in visited) / len(visited) / avg_away
    away_defence = sum(m[2] for m in visited) / len(visited) / avg_home
    xg_home = avg_home * home_attack * away_defence
    xg_away = avg_away * away_attack * home_defence

    def poisson(k, mean):
        return math.exp(-mean) * mean ** k / math.factorial(k)

    win = draw = loss = 0.0
    for h in range(11):
        for a in range(11):
            p = poisson(h, xg_home) * poisson(a, xg_away)
            if h > a:
                win += p
            elif h == a:
                draw += p
            else:
                loss += p
    total = win + draw + loss
    return win / total, draw / total, loss / total


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit('Usage: python formline.py matches.csv "Home Team" "Away Team"')
    path, home, away = sys.argv[1:]
    win, draw, loss = predict(load_matches(path), home, away)
    print(f"{home} win: {win:.0%} | Draw: {draw:.0%} | {away} win: {loss:.0%}")
