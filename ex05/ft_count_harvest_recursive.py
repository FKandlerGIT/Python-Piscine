


#def ft_count_harvest_recursive(x, y):

#	y = int(y)
#	x = int(x)
#	if y != x:
#		ft_count_harvest_recursive( x, y + 1)
#		print("Day:",y)
#	if x  ==  0:
#		print("Harvest Time")
	

#x = input("Days until harvest:")
#x = int(x)
#ft_count_harvest_recursive(x, 1)
#def ft_count_harvest_recursive(x, y):

def ft_count_harvest_recursive(x, y):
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