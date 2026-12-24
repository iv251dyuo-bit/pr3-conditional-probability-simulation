import random


def simulate_variant1_routers(n_trials=100000, seed=42):
    """
    Блок 2. Варіант 1: Каскадна відмова маршрутизаторів (незалежні та сумісні події).
    P(A) = P(F1) = 0.15, P(B) = P(F2) = 0.10.
    Теорія:
      P(A n B) = 0.15 * 0.10 = 0.015
      P(A u B) = 0.15 + 0.10 - 0.015 = 0.235
      P(A | B) = 0.15
      P(A | A u B) = 0.15 / 0.235 ≈ 0.6383
    """
    p_a_true = 0.15
    p_b_true = 0.10
    p_ab_true = p_a_true * p_b_true
    p_a_ub_true = p_a_true + p_b_true - p_ab_true
    p_a_given_b_true = p_a_true
    p_b_given_a_true = p_b_true
    p_a_given_aub_true = p_a_true / p_a_ub_true

    rng = random.Random(seed)
    cnt_a = 0
    cnt_b = 0
    cnt_ab = 0
    cnt_aub = 0

    for _ in range(n_trials):
        f1 = rng.random() < p_a_true
        f2 = rng.random() < p_b_true
        if f1:
            cnt_a += 1
        if f2:
            cnt_b += 1
        if f1 and f2:
            cnt_ab += 1
        if f1 or f2:
            cnt_aub += 1

    stat = {
        "P(A)": cnt_a / n_trials,
        "P(B)": cnt_b / n_trials,
        "P(A ∩ B)": cnt_ab / n_trials,
        "P(A ∪ B)": cnt_aub / n_trials,
        "P(A | B)": (cnt_ab / cnt_b) if cnt_b else 0.0,
        "P(B | A)": (cnt_ab / cnt_a) if cnt_a else 0.0,
        "P(A | A ∪ B)": (cnt_a / cnt_aub) if cnt_aub else 0.0,
    }
    theor = {
        "P(A)": p_a_true,
        "P(B)": p_b_true,
        "P(A ∩ B)": p_ab_true,
        "P(A ∪ B)": p_a_ub_true,
        "P(A | B)": p_a_given_b_true,
        "P(B | A)": p_b_given_a_true,
        "P(A | A ∪ B)": p_a_given_aub_true,
    }
    return theor, stat


def simulate_block4_variant1_mesh(n_trials=100000, seed=42):
    """
    Блок 4. Варіант 1: Надійність Microservice Mesh.
    3 послідовні мікросервіси з доступністю p1=0.99, p2=0.98, p3=0.95.
    Теоретична доступність: P = 0.99 * 0.98 * 0.95 = 0.92169.
    """
    p1, p2, p3 = 0.99, 0.98, 0.95
    p_exact = p1 * p2 * p3

    rng = random.Random(seed)
    ok_all = 0
    fail_s1 = 0
    fail_s2 = 0
    fail_s3 = 0

    for _ in range(n_trials):
        s1 = rng.random() < p1
        s2 = rng.random() < p2
        s3 = rng.random() < p3
        if s1 and s2 and s3:
            ok_all += 1
        else:
            if not s1:
                fail_s1 += 1
            if not s2:
                fail_s2 += 1
            if not s3:
                fail_s3 += 1

    fail_total = n_trials - ok_all
    shares = {
        "s1_share_of_fails": (fail_s1 / fail_total) if fail_total else 0.0,
        "s2_share_of_fails": (fail_s2 / fail_total) if fail_total else 0.0,
        "s3_share_of_fails": (fail_s3 / fail_total) if fail_total else 0.0,
    }
    return p_exact, ok_all / n_trials, shares


if __name__ == "__main__":
    N = 100000
    theor, stat = simulate_variant1_routers(n_trials=N)
    print(f"=== Блок 2: Варіант 1 (Маршрутизатори), N = {N} ===")
    for k in theor:
        print(f"{k:<14} | теор={theor[k]:.5f} | стат={stat[k]:.5f} | Δ={abs(stat[k]-theor[k]):.5f}")

    p_ex, p_st, shares = simulate_block4_variant1_mesh(n_trials=N)
    print(f"\n=== Блок 4: Варіант 1 (Microservice Mesh), N = {N} ===")
    print(f"P_exact={p_ex:.5f} | P_stat={p_st:.5f} | Δ={abs(p_st-p_ex):.5f}")
    print(f"Частки відмов серед невдалих запитів: {shares}")
