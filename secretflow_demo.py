import secretflow as sf

sf.init(parties=['alice', 'bob'], address='local', debug_mode=True)

# 创建两方的"保险箱"（PYU）
alice = sf.PYU('alice')
bob   = sf.PYU('bob')

# ========== 1. 各自把钱放进自己的保险箱 ==========
# Alice 在本地输入：我有 35 万
# Bob 在本地输入：我有 42 万
# 这两行代码执行后，driver（主程序）看不到具体数字
alice_saving = alice(lambda: 35)()
bob_saving   = bob(lambda: 42)()

# ========== 2. 各自在保险箱里做计算 ==========
# 假设两人明年还能各攒 10 万，各自本地算明年的存款
def next_year(money):
    return money + 10

alice_future = alice(next_year)(alice_saving)  # Alice 本地算：35 + 10 = 45
bob_future   = bob(next_year)(bob_saving)      # Bob 本地算：42 + 10 = 52

# ========== 3. 打开保险箱看结果（reveal）==========
a = sf.reveal(alice_future)
b = sf.reveal(bob_future)
total = a + b

print(f"Alice 明年有: {a} 万")
print(f"Bob 明年有:   {b} 万")
print(f"两人合计:     {total} 万")
print(f"够 100 万首付吗: {'够' if total >= 100 else '不够'}")