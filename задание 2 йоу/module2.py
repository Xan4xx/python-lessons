def proverka_vhoda(nach_skorost, kon_skorost, vremya):
    try:
        nach_skorost = float(nach_skorost)
        kon_skorost = float(kon_skorost)
        vremya = float(vremya)
    except (ValueError, TypeError):
        print("Ошибка: параметры должны быть числами")
        return False, None, None, None

    if vremya == 0:
        print("Ошибка: время не может быть равно 0")
        return False, None, None, None

    return True, nach_skorost, kon_skorost, vremya



def raschet_rasst(func):
    def obertka(nach_skorost, kon_skorost, vremya):
        is_valid, nach_skorost, kon_skorost, vremya = proverka_vhoda(
            nach_skorost, kon_skorost, vremya
        )
        if not is_valid:
            return None

        usk = func(nach_skorost, kon_skorost, vremya)

        if usk is None:
            return None

        rasst = nach_skorost * vremya + (usk * vremya**2) / 2

        print("Пройденное расстояние:", rasst, "единиц длины")

        return usk

    return obertka



def raschet_usk(nach_skorost, kon_skorost, vremya):
    try:
        usk = (kon_skorost - nach_skorost) / vremya
        print("Ускорение:", usk, "единиц ускорения")
        return usk
    except Exception as e:
        print("Ошибка при вычислении ускорения:", e)
        return None


if __name__ == "__main__":
    print("Тест 1 (корректные данные):")
    raschet_usk(0, 10, 5)

    print("\nТест 2 (время = 0):")
    raschet_usk(0, 10, 0)

    print("\nТест 3 (нечисловые данные):")
    raschet_usk("abc", 10, 5)

    print("\nТест 4 (дробные числа):")
    raschet_usk(1.5, 7.2, 3.1)
