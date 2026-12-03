# The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

def count_rectangles(grid):
  grid = grid.split()
  res = 0

  for l_index, line in enumerate(grid):
    print("line:", l_index, grid[l_index])

    for c_index, char in enumerate(line):
      if char == "#":
        ft = c_index
        for i in range((ft + 1), (len(line))):
          if (line[i] == "#"):
            st = i
            # print(ft, st)
            next_index = (l_index + (st - ft))
            if next_index < len(grid):
              next_line = grid[next_index]
              if (next_line[ft] == "#" and next_line[st] == "#"):
                res += 1

  return res

with open(file="inputs/day-3.txt", mode="r", encoding="utf-8") as input:
  input = input.read()
  print(count_rectangles(input))