def ft_count_harvest_iterative(x, y):
    		x = int(x)
		y = int(y)
	
		if x >= 0:
			ft_count_harvest_recursive(x - 1, y)
		else:
			print("Harvest Time")
		print("Day:", x)

	
x = input("Days until harvest:")
x = int(x)
ft_count_harvest_recursive(x, x)