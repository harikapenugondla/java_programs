package java_programs;
import java.util.Scanner;
public class unitconversion {
    public static void main(String[]args){
    Scanner sc=new Scanner(System.in);
    System.out.println("enter temperature in celcius");
    double celcius=sc.nextDouble();
    double fahrenheit=(celcius*9.0/5.0)+32;
    System.out.println("Fahrenheit"+fahrenheit);   
    System.out.println("enter  distance in kilometers");
    double kilometer=sc.nextDouble();
    double meter=kilometer*1000;
    System.out.println("meter"+meter);
    sc.close();
    }

    
}
