import timeit

names = [f"user{i}" for i in range(100_000)]
as_set = set(names)
t_list = timeit.timeit(lambda: "user99999" in names, number=200)
t_set = timeit.timeit(lambda: "user99999" in as_set, number=200)
print(f"list: {t_list * 1000:.1f} ms")
print(f"set:  {t_set * 1000:.3f} ms")
print(f"set is about {t_list / t_set:,.0f}× faster here")
