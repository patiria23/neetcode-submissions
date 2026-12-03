class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> sCount = new HashMap<>();
        HashMap<Character, Integer> tCount = new HashMap<>();

        for(char letter : s.toCharArray()) {
            if(sCount.containsKey(letter)) {
                sCount.put(letter, sCount.get(letter) + 1);
            } else {
                sCount.put(letter, 1);
            }
        }

        for(char letter : t.toCharArray()) {
            if(tCount.containsKey(letter)) {
                tCount.put(letter, tCount.get(letter) + 1);
            } else {
                tCount.put(letter, 1);
            }
        }

        if(sCount.equals(tCount)) {
            return true;
        }

        return false;

    }
}
