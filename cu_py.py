def run_for_rand(f):
	def wa():
		import time
		import random
		try:
			rand = random.randint(1,10)
			if rand % 2 == 0:
				start_time = time.perf_counter()
				f()
				end_time = time.perf_counter()
				elapsed_time = end_time - start_time
				print(f"Pass Function (OK) ----------- Execution time: {elapsed_time:.4f} seconds")
			else:
				time.sleep(0.5)
				raise ValueError("Rand Number Error")
		except Exception as e:
			print(f"e => {e}")
	return wa

@run_for_rand
def connect():
    import time
    time.sleep(0.5)
    print("Is Connection...:)")
for i in range(10):
	connect()
        