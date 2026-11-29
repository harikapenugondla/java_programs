package java_programs;

public class methodoverloading {
    int add(int a,int b){
        return a+b;
    } 
    int add(int a,int b,int c){
        return a+b+c;
    } 
    double add(double a,double b){
        return a+b;
    }  
    public static void main(String[]args){
        methodoverloading obj=new methodoverloading();
        System.out.println("sum of two integers"+obj.add(1,3));
        System.out.println("sum of three integers "+obj.add(1,3,4));
        System.out.println("sum of two double"+obj.add(3.6,6.0));
    }
}
