/******************************************************************************

                            Online Java Compiler.
                Code, Compile, Run and Debug java program online.
Write your code in this editor and press "Run" button to execute it.

*******************************************************************************/

import java.util.*;
import java.lang.*;

/*
 A small helper interface to be passed via init(Helper05 helper).
 The real environment (e.g., platform) may provide a Helper05 with logging methods.
*/
interface Helper05 {
    void print(String s);
}

class Order {
    String orderId;
    String restaurantId;
    String foodItemId;
    boolean rated;
    int rating; // last given rating (1..5)

    Order(String orderId, String restaurantId, String foodItemId) {
        this.orderId = orderId;
        this.restaurantId = restaurantId;
        this.foodItemId = foodItemId;
        this.rated = false;
        this.rating = 0;
    }
}

class FoodStats {
    long sum;   // sum of ratings
    int count;  // number of ratings

    FoodStats() {
        this.sum = 0;
        this.count = 0;
    }

    void addRating(int rating) {
        sum += rating;
        count += 1;
    }

    double average() {
        if (count == 0) return 0.0;
        return (double) sum / (double) count;
    }
}

class RestaurantStats {
    String restaurantId;
    long sum;   // sum of all ratings for restaurant
    int count;  // number of ratings for restaurant
    // per-food stats
    Map<String, FoodStats> foodStats;

    RestaurantStats(String restaurantId) {
        this.restaurantId = restaurantId;
        this.sum = 0;
        this.count = 0;
        this.foodStats = new HashMap<>();
    }

    void addRatingForFood(String foodItemId, int rating) {
        FoodStats fs = foodStats.get(foodItemId);
        if (fs == null) {
            fs = new FoodStats();
            foodStats.put(foodItemId, fs);
        }
        fs.addRating(rating);

        // update overall restaurant stats
        sum += rating;
        count += 1;
    }

    double average() {
        if (count == 0) return 0.0;
        return (double) sum / (double) count;
    }

    FoodStats getFoodStats(String foodItemId) {
        return foodStats.getOrDefault(foodItemId, new FoodStats());
    }
}

class Main {
    private Helper05 helper;
    private Map<String, Order> orders;  // orderId -> Order
    private Map<String, RestaurantStats> restaurants; // restaurantId -> RestaurantStats

    public Main() {
        // Constructor
    }

    // Use init to initialize helper and instance variables
    public void init(Helper05 helper) {
        this.helper = helper;
        this.orders = new HashMap<>();
        this.restaurants = new HashMap<>();
        if (this.helper != null) this.helper.print("Initialized Solution");
    }

    // Create order mapping. Assume inputs are valid (as per prompt)
    public void orderFood(String orderId, String restaurantId, String foodItemId) {
        // create order and save
        Order o = new Order(orderId, restaurantId, foodItemId);
        orders.put(orderId, o);

        // ensure restaurant entry exists (so it shows up in queries if needed)
        restaurants.putIfAbsent(restaurantId, new RestaurantStats(restaurantId));

        if (helper != null) helper.print("orderFood: " + orderId + " placed at " + restaurantId + " for " + foodItemId);
    }

    // Rate an existing order; update both restaurant and restaurant->food stats
    public void rateOrder(String orderId, int rating) {
        Order o = orders.get(orderId);
        if (o == null) {
            if (helper != null) helper.print("rateOrder: invalid orderId " + orderId);
            return; // per prompt orderId will always be valid; defensive check
        }
        if (o.rated) {
            if (helper != null) helper.print("rateOrder: order " + orderId + " already rated; ignoring");
            return; // assume rating only once
        }

        o.rated = true;
        o.rating = rating;

        // ensure restaurant exists
        restaurants.putIfAbsent(o.restaurantId, new RestaurantStats(o.restaurantId));
        RestaurantStats rs = restaurants.get(o.restaurantId);
        rs.addRatingForFood(o.foodItemId, rating);

        if (helper != null) helper.print("rateOrder: " + orderId + " rated " + rating + " for " + o.restaurantId + " / " + o.foodItemId);
    }

    // Rounding formula required for Java: (double)((int)((rating+0.05)*10))/10.0
    private double roundOneDecimalJava(double val) {
        return (double) ((int) ((val + 0.05) * 10)) / 10.0;
    }

    // Get top restaurants for a specific food item
    public List<String> getTopRestaurantsByFood(String foodItemId) {
        List<RestaurantEntry> ratedList = new ArrayList<>();
        List<String> unratedList = new ArrayList<>();

        for (Map.Entry<String, RestaurantStats> e : restaurants.entrySet()) {
            String rid = e.getKey();
            RestaurantStats rs = e.getValue();
            FoodStats fs = rs.foodStats.get(foodItemId);
            if (fs == null || fs.count == 0) {
                // This restaurant either does not sell the food item or has no ratings for it.
                // The prompt suggests restaurants that sell the item should be considered; but since we do not have a
                // separate "menu" dataset, we include restaurants that have a FoodStats entry only if they were ever
                // referenced in an order for that food item (i.e., have an entry).
                // Here, treat fs==null as "unrated for this food" and push to unrated.
                unratedList.add(rid);
            } else {
                double avg = fs.average();
                double rounded = roundOneDecimalJava(avg);
                ratedList.add(new RestaurantEntry(rid, rounded));
            }
        }

        // Sort ratedList by rating desc, then restaurantId lexicographically ascending
        Collections.sort(ratedList, new Comparator<RestaurantEntry>() {
            @Override
            public int compare(RestaurantEntry a, RestaurantEntry b) {
                if (Double.compare(b.rating, a.rating) != 0) {
                    return Double.compare(b.rating, a.rating); // descending rating
                }
                return a.restaurantId.compareTo(b.restaurantId); // asc lexicographic
            }
        });

        // Sort unrated lexicographically ascending (so deterministic)
        Collections.sort(unratedList);

        // Combine, take top 20
        List<String> result = new ArrayList<>();
        for (RestaurantEntry re : ratedList) {
            result.add(re.restaurantId);
            if (result.size() >= 20) break;
        }
        if (result.size() < 20) {
            for (String rid : unratedList) {
                result.add(rid);
                if (result.size() >= 20) break;
            }
        }

        if (helper != null) helper.print("getTopRestaurantsByFood(" + foodItemId + ") -> " + result);
        return result;
    }

    // Get top restaurants by overall rating
    public List<String> getTopRatedRestaurants() {
        List<RestaurantEntry> ratedList = new ArrayList<>();
        List<String> unratedList = new ArrayList<>();

        for (Map.Entry<String, RestaurantStats> e : restaurants.entrySet()) {
            String rid = e.getKey();
            RestaurantStats rs = e.getValue();
            if (rs.count == 0) {
                unratedList.add(rid);
            } else {
                double avg = rs.average();
                double rounded = roundOneDecimalJava(avg);
                ratedList.add(new RestaurantEntry(rid, rounded));
            }
        }

        // Sort ratedList by rating desc, then restaurantId asc
        Collections.sort(ratedList, new Comparator<RestaurantEntry>() {
            @Override
            public int compare(RestaurantEntry a, RestaurantEntry b) {
                if (Double.compare(b.rating, a.rating) != 0) {
                    return Double.compare(b.rating, a.rating);
                }
                return a.restaurantId.compareTo(b.restaurantId);
            }
        });

        // Unrated: sort lexicographically
        Collections.sort(unratedList);

        // Combine top 20
        List<String> result = new ArrayList<>();
        for (RestaurantEntry re : ratedList) {
            result.add(re.restaurantId);
            if (result.size() >= 20) break;
        }
        if (result.size() < 20) {
            for (String rid : unratedList) {
                result.add(rid);
                if (result.size() >= 20) break;
            }
        }

        if (helper != null) helper.print("getTopRatedRestaurants() -> " + result);
        return result;
    }

    // Helper class to sort entries
    private static class RestaurantEntry {
        String restaurantId;
        double rating;

        RestaurantEntry(String restaurantId, double rating) {
            this.restaurantId = restaurantId;
            this.rating = rating;
        }
    }

    // -----------------------
    // For local testing only (not required by platform). You can remove main in the platform submission.
    public static void main(String[] args) {
        // Minimal test using a simple Helper05 implementation that prints to console
        Helper05 h = new Helper05() {
            public void print(String s) {
                System.out.println(s);
            }
        };

        Main sol = new Main();
        sol.init(h);

        sol.orderFood("order-0", "restaurant-0", "food-1");
        sol.rateOrder("order-0", 3);

        sol.orderFood("order-1", "restaurant-2", "food-0");
        sol.rateOrder("order-1", 1);

        sol.orderFood("order-2", "restaurant-1", "food-0");
        sol.rateOrder("order-2", 3);

        sol.orderFood("order-3", "restaurant-2", "food-0");
        sol.rateOrder("order-3", 5);

        sol.orderFood("order-4", "restaurant-0", "food-0");
        sol.rateOrder("order-4", 3);

        sol.orderFood("order-5", "restaurant-1", "food-0");
        sol.rateOrder("order-5", 4);

        sol.orderFood("order-6", "restaurant-0", "food-1");
        sol.rateOrder("order-6", 2);

        sol.orderFood("order-7", "restaurant-0", "food-1");
        sol.rateOrder("order-7", 2);

        sol.orderFood("order-8", "restaurant-1", "food-0");
        sol.rateOrder("order-8", 2);

        sol.orderFood("order-9", "restaurant-1", "food-0");
        sol.rateOrder("order-9", 4);

        System.out.println("Top restaurants for food-0: " + sol.getTopRestaurantsByFood("food-0"));
        System.out.println("Top restaurants for food-1: " + sol.getTopRestaurantsByFood("food-1"));
        System.out.println("Top rated restaurants: " + sol.getTopRatedRestaurants());
    }
}
