package java_programs;

public class staticnested {
    static int number=100;
    static class inner{
        void display(){
            System.out.println("number"+number);
        }
    }
    public static void main(String[]args){
        staticnested.inner obj=new staticnested.inner();
        obj.display();
    }
    
}
