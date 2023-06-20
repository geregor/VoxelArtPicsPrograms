from pyvox.models import Color

pal = [
	{
		'color': Color(181,151,3,255),
		'id': 1
	},
	{
		'color': Color(181,132,36,255),
		'id': 2
	},
	{
		'color': Color(210,84,35,255),
		'id': 3
	},
	{
		'color': Color(113,76,76,255),
		'id': 4
	},
	{
		'color': Color(91,68,61,255),
		'id': 5
	},
	{
		'color': Color(102,74,71,255),
		'id': 6
	},
	{
		'color': Color(89,40,15,255),
		'id': 7
	},
	{
		'color': Color(54,37,35,255),
		'id': 8
	},
	{
		'color': Color(139,101,97,255),
		'id': 9
	},
	{
		'color': Color(43,66,93,255),
		'id': 10
	},
	{
		'color': Color(127,157,20,255),
		'id': 11
	},
	{
		'color': Color(150,111,19,255),
		'id': 12
	},
	{
		'color': Color(34,28,28,255),
		'id': 13
	},
	{
		'color': Color(102,74,71,255),
		'id': 14
	}
]

def palala ():
	mas = []
	for i in pal:
		mas.append(i['color'])
	return mas