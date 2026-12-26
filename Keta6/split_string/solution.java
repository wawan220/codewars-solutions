public class StringSplit {
    public static String[] solution(String s) {
      
       if (s.length()%2!=0) {
          s+="_";
        }
      
         String[] array=s.split("(?<=\\G.{2})");


        return array;

   }
}