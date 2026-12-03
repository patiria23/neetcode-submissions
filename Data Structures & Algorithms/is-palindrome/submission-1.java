class Solution {
    public boolean isPalindrome(String s) {
       //if even number of letters, split in two and check if both sides equal.
       //if non even, check the same thing.
       
       StringBuilder newStr = new StringBuilder();
       for(char c : s.toCharArray()) {
            if(Character.isLetterOrDigit(c)) {
                newStr.append(Character.toLowerCase(c));
            }
       }
       return newStr.toString().equals(newStr.reverse().toString());
    }
}
