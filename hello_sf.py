import secretflow as sf
import numpy as np

# 1. 初始化：debug 模式绕过 SIMULATION 的 bug
sf.init(parties=['alice', 'bob'], address='local', debug_mode=True)

# 2. 创建两方的明文计算设备
alice = sf.PYU('alice')
bob   = sf.PYU('bob')

# 3. 各方本地准备数据
alice_data = alice(np.array)([10, 20, 30]) #注意，在实际场景下，这是alice机器上跑的
bob_data   = bob(np.array)([5, 5, 5])#注意，在实际场景下，这是bob机器上跑的

# 4. 各方本地求和
alice_sum = alice(np.sum)(alice_data)
bob_sum   = bob(np.sum)(bob_data)

# 5. reveal 后汇总
print(f"Alice 本地和: {sf.reveal(alice_sum)}")
print(f"Bob 本地和:   {sf.reveal(bob_sum)}")
print(f"联合总和:     {sf.reveal(alice_sum) + sf.reveal(bob_sum)}")