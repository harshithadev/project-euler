/*
Project Euler Problem 112: Bouncy Numbers
https://projecteuler.net/problem=112

Answer: 1587000

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/112/
*/

public class Problem0112 {
    static boolean isBouncy(int n) {
        boolean inc=false, dec=false; int prev=n%10; n/=10;
        while(n>0){int d=n%10;if(d<prev)inc=true;else if(d>prev)dec=true;if(inc&&dec)return true;prev=d;n/=10;}
        return false;
    }
    public static void main(String[] args) {
        int bouncy=0;
        for(int n=1;;n++){if(isBouncy(n))bouncy++;if(bouncy*100==n*99){System.out.println(n);return;}}
    }
}
