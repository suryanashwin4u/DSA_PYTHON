// Given two strings a and b, print them on the same line with a single space between them. Print a newline after the output.

// Examples:

// Input: a = "Hello", b = "World"
// Output: Hello World
// Explanation: a and b are printed in a single line and a space separates them.
// Input: a = "Geeks", b = "for"
// Output: Geeks for
// Explanation: a and b are printed in a single line and a space separates them.
// Constraints:

// 1 ≤ a.size(), b.size() ≤ 100

// Expected Complexities
// Time Complexity: O(1)
// Auxiliary Space: O(1)


import java.util.Scanner;

class GFG {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String a = sc.next();
        String b = sc.next();
        System.out.println(a + " " + b);
        sc.close();
    }
}