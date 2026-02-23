alphabet = [ # type: ignore
	[0, 1, 0, 0, 0, 1], # A
	[1, 0, 1, 0, 1, 1], # B
	[0, 0, 1, 0, 0, 1], # C
	[0, 0, 1, 1, 1, 0], # D
	[0, 0, 0, 1, 1, 1], # E
	[1, 0, 0, 1, 1, 0], # F
	[1, 0, 1, 1, 1, 0], # G
	[0, 1, 0, 1, 0, 0], # H
	[0, 1, 0, 0, 0, 0], # I
	[1, 1, 0, 0, 0, 0], # J
	[0, 0, 1, 1, 0, 1], # K
	[0, 0, 1, 1, 0, 0], # L
	[0, 1, 0, 1, 1, 1], # M
	[0, 1, 0, 1, 1, 0], # N
	[1, 1, 1, 1, 0, 0], # O
	[1, 0, 0, 1, 0, 1], # P
	[1, 1, 1, 1, 1, 0], # Q
	[1, 0, 0, 1, 1, 1], # R
	[1, 0, 1, 0, 1, 0], # S
	[1, 0, 0, 1, 0, 0], # T
	[0, 1, 1, 1, 0, 0], # U
	[0, 0, 0, 1, 0, 1], # V
	[0, 0, 1, 0, 1, 1], # W
	[0, 0, 0, 0, 1, 1], # X
	[0, 1, 1, 0, 1, 0], # Y
	[1, 0, 1, 0, 0, 1], # yep, Z
]

combinations: list = []

def find_combinations():
	# hard coded for list of 6 bits, 2 always active
	
	# indices
	anchor: int = 5
	pointer: int = anchor-1

	# starting from right of list, moving left(binary style)
	while anchor >= 1:
		while pointer >= 0:
			pair: list = [0, 0, 0, 0, 0, 0]

			# set two bits active
			pair[anchor] = 1
			pair[pointer] = 1

			# print(pair)
			combinations.append(pair)

			pointer -= 1
			# print(anchor)

		# print('now we shift up')
		anchor -= 1
		pointer = anchor - 1

find_combinations()
print(len(combinations))

def is_in(item, letter):
	# hardcoded, to list of 6 elements
	for i in range(6):

		# if the bit in the item is active
		if item[i] == 1:
			# if same bit in letter is active
			if letter[i] == 1:
				# good, check next letter
				continue
			# if any active bit in ITEM isn't active in LETTER
			return "NOT_INCLUDED"
	# if all bits passed the test
	return "INCLUDED"

# tally the number of times each combo is included in any data item.
totals = []
for i in combinations:
	totals.append(0)
# [3, 0, 1, ...] would mean combinations[0] is in 3 letters.

def count_all_matches(combinations, data):
	for index, c in enumerate(combinations):
		for d in data:
			if is_in(c, d) == 'INCLUDED':
				totals[index] += 1

count_all_matches(combinations, alphabet)

# need to match totals with combinations.

# cannot use dictionary -> cant hash lists, cant have repeated ID

# sets are unordered. painful to see top hits.

# [count, [combo]]

for i in totals:
	print(totals[i])
	print(combinations[i])