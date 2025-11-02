import java.util.HashMap;

public class Metodos{
    private String name;
    private Double price;

    public  Metodos(){

    }

    public  Metodos (String name,Double price){
        this.name=name;
        this.price=price;
    }

    public void newMetodo(){
        System.out.println("name");
    }
public static void main(String args[]){

    Metodos metodos = new Metodos();
    metodos.name="Messi";
    metodos.price=12.2;

    metodos.newMetodo();
    HashMap<Integer,String> map = new HashMap<>();
    
    map.put(1, "uno");
    System.err.println(map);
    

    int a=0;
    while(a<9){
        System.out.println(a);
        a++;
    }

    for (int i=0; i<10; i++) {

    }
    
    

  }

}