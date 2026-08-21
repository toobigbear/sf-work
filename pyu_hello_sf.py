import secretflow as sf
#另一个例子，跟hello_sf例子一致
sf.init(parties=['alice', 'bob'], address='local', debug_mode=True)

alice = sf.PYU('alice')
bob   = sf.PYU('bob')

# 1. 各方本地准备数据（数据不出本地）
alice_data = alice(lambda: [10, 20, 30, 40, 50])()
bob_data   = bob(lambda: [5, 15, 25, 35, 45])()

# 2. 各方在本地独立做统计（不涉及跨设备传参）
alice_sum = alice(lambda x: sum(x))(alice_data)
alice_cnt = alice(lambda x: len(x))(alice_data)

bob_sum = bob(lambda x: sum(x))(bob_data)
bob_cnt = bob(lambda x: len(x))(bob_data)

# 3. reveal 后汇总比较（driver 端才能看到结果）
a_total = sf.reveal(alice_sum)
a_count = sf.reveal(alice_cnt)
b_total = sf.reveal(bob_sum)
b_count = sf.reveal(bob_cnt)

print(f"Alice 总和: {a_total}, 数量: {a_count}, 平均值: {a_total/a_count}")
print(f"Bob 总和:   {b_total}, 数量: {b_count}, 平均值: {b_total/b_count}")
print(f"联合总和:   {a_total + b_total}")
print(f"联合平均:   {(a_total + b_total) / (a_count + b_count)}")