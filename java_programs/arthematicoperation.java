package java_programs;
import java.util.Scanner;
public class arthematicoperation {
    public static void main(String[]args){
    Scanner sc =new Scanner(System.in);
    System.out.println("enter first number");
    int a=sc.nextInt();
    System.out.println("enter second number");
    int b=sc.nextInt();
    System.out.println("addition="+(a+b));
    System.out.println("substraction="+(a-b));
    System.out.println("multiplication="+(a*b));
    System.out.println("division="+(a/b));
    System.out.println("modulus="+(a%b));
    sc.close();
    }




    
}
