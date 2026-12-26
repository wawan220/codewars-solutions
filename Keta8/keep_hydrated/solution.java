public class KeepHydrated  {

  public int Liters(double time)  {
    
    //Your code goes here!
   double lit=0.5;              //liters/hour variable 
   double hyd= lit * time;      //multiply liters by time
   int value = (int)hyd;        //kreate an integer out of double 
   return value;                // return statement
  
  }

}