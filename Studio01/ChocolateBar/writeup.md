# Problem Statement
Given a Hershey's chocolate bar composed of m x n small rectangles, what is the minimum number of breaks to separate it into its constituent parts? A break is defined as a fracture applied along an entire line. In the image given below, there are 5 possible breaks one could choose for the first break - one along each of the vertical lines (3) and one along each horizontal line (2) for a total of 5.

![Hershey Chocolate Bar](Hershey_chocolate_bar.jpg)

Image from Wikipedia under cc license.


A break can only apply to one connected piece. I.e. we cannot break multiple separate pieces at the same time.

Input
The first line of input contains m, and the second line of input contains n.

Output
Print the minimum number of breaks required to break the bar into its constituent parts.

# Example Execution

### Sample Input
```text
2
2
```
### Sample Output
```text 
OUTPUT 3
```