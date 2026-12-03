class Solution {
    String str = "";
    List<Integer> lengths = new ArrayList<>();

    public String encode(List<String> strs) {
        //1. concatenate string with the number of characters in it
        //2. concatenate strings and have a separate array with the length
        //of each string

        for(String curr : strs) {
            lengths.add(curr.length());
            str = str + curr;
        }

        return str;

    }

    public List<String> decode(String str) {
        List<String> finalArray = new ArrayList<>();
        int indexStr = 0;
        int indexArr = 0;
        for(int length : lengths) {
            String toAdd = "";
            for(int i = length; i > 0; i--) {
                toAdd = toAdd + str.charAt(indexStr);
                indexStr++;
            }
            finalArray.add(toAdd);
        }

        return finalArray;
    }
}
