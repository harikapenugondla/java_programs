package java_programs;

public class varargsdemo {
    static int sum(int... numbers){
        int total=0;
        for(int n:numbers){
            total+=n;
        }
        return total;
    }
        public static void main(String[]args){
            System.out.println("sum="+sum(1,2,3,4));
        }

    

    
}
