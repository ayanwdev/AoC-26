import { readFileSync } from "node:fs";

const distance_between = (d_from, d_to) => {
  const colors = "roygbv".split("");

  const f = colors.indexOf(d_from);
  const t = colors.indexOf(d_to);

  process.stdout.write("(from=" + d_from + "," + f);
  process.stdout.write(";to=" + d_to + "," + t + ")\n");

  if (f === t) {
    return colors.length;
  } else if (f < t) {
    return t - f;
  } else if (f > t) {
    return t - f + 6;
  }
};

// roygbv
// console.log(distance_between("g", "g"))   // 6
// console.log(distance_between("o", "b"))   // 3
// console.log(distance_between("y", "r"))   // 4

const calculate_distance = (instruct) => {
  instruct = instruct.split("")
  let res = distance_between("r", instruct[0]);

  instruct.forEach((i, index) => {
    console.log(i, index, res);
    if (index < instruct.length - 1) {
      res += distance_between(i, instruct[index + 1]);
    }
  });

  return res;
};

console.log(
  calculate_distance(
    readFileSync("inputs/day-2.txt", { flag: "r", encoding: "utf-8" }),
  ),
);
