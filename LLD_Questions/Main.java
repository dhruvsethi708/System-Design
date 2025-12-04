/******************************************************************************

                            Online Java Compiler.
                Code, Compile, Run and Debug java program online.
Write your code in this editor and press "Run" button to execute it.

*******************************************************************************/

import java.util.*;

class Order{
    String orderId;
    String restaurantId;
    String itemId;
    
    Order(String orderId, String restaurantId, String itemId){
        this.orderId = orderId;
        this.restaurantId = restaurantId;
        this.itemId = itemId;
    }
}


class FoodStats{
    int orderCount;
    
    FoodStats(){
        this.orderCount = 0;
    }
    
    void incrementOrder(){
        orderCount++;
    }
}

class RestaurantStats{
    String restaurantId;
    Map<String, FoodStats> foodStats;
    
    RestaurantStats(String restaurantId){
        this.restaurantId = restaurantId;
        this.foodStats = new HashMap();
    }
    
    FoodStats getFoodStats(String itemId){
        return foodStats.computeIfAbsent(itemId, k -> new FoodStats());
    }

    
    void recordOrder(String itemId){
        FoodStats stats = getFoodStats(itemId);
        stats.incrementOrder();
    }
    
    void printStats(){
        System.out.println("Restaurant: " + restaurantId);
        
        for (Map.Entry<String, FoodStats> entry : foodStats.entrySet()) {
            System.out.println("  " + entry.getKey() + " -> Orders: " + entry.getValue().orderCount);
        }
    }
}


public class Main
{
    
    private Map<String, Order> orders = new HashMap<>();
    private Map<String, RestaurantStats> restaurants = new HashMap<>();
    
    public void recordOrder(Order order){
        orders.put(order.orderId, order);
        restaurants.computeIfAbsent(order.restaurantId, k -> new RestaurantStats(k)).recordOrder(order.itemId);
    }
    
    public void printAllStats() {
        for (RestaurantStats rs : restaurants.values()) {
            rs.printStats();
        }
    }
    
    // public Main(){
        
    // }
    
    
    
	public static void main(String[] args) {
// 		System.out.println("Hello World");

        Main system = new Main();
        
        system.recordOrder(new Order("O1", "Sethi Restaurant", "Butter Chicken"));
        system.recordOrder(new Order("O2", "Sethi Restaurant", "Tandoori Chicken"));
        system.recordOrder(new Order("O3", "Dominoz", "Pizza"));
        system.recordOrder(new Order("O4", "MacD", "Burger"));
        system.recordOrder(new Order("O5", "Sethi Restaurant", "Butter Chicken"));
        system.recordOrder(new Order("O6", "MacD", "Burger"));
        
        system.printAllStats();
	}
}