// https://leetcode.com/problems/design-add-and-search-words-data-structure/?envType=study-plan-v2&envId=top-interview-150
// Time complexity: O(26 ^ L) worst-case search (up to 26 choices per '.' across a word of length L; O(L) with no dots)
// Space complexity: O(L) recursion stack per search call (where L is the number of letters in the input word)

class WordDictionary {

    private Node root;
    private class Node {
        Node[] children = new Node[26];
        boolean wordEnd = false;
    }

    public WordDictionary() {
        this.root = new Node();
    }
    
    public void addWord(String word) {

        Node currentNode = root;

        for(int i=0;i<word.length();i++) {

            int idx = word.charAt(i) -'a';
            if(currentNode.children[idx]!=null) {
                currentNode = currentNode.children[idx];
            } else {
                Node newNode = new Node();
                currentNode.children[idx]=newNode;
                currentNode = newNode;
            }
        }

        currentNode.wordEnd = true;
    }
    
    public boolean search(String word) {
        return dfs(word, 0, root);
    }

    private boolean dfs(String word, int depth, Node node) {
        
        int len = word.length();
        // Base case
        if(node == null) return false;
        if(depth >= len) return false;

        char letter = word.charAt(depth);
        depth = depth + 1;
        boolean returnVal = false;

        if(letter == '.') {
            for(Node childNode: node.children) {

                if(depth == len && childNode!=null && childNode.wordEnd) { return true;}
                if(dfs(word, depth, childNode)) { return true;}
            }
        } else if (node.children[letter-'a'] != null) {
            Node childNode = node.children[letter - 'a'];
            if(depth == len && childNode.wordEnd) { return true;}
            returnVal = dfs(word, depth, childNode);
        }

        return returnVal;
    }
}

/**
 * Your WordDictionary object will be instantiated and called as such:
 * WordDictionary obj = new WordDictionary();
 * obj.addWord(word);
 * boolean param_2 = obj.search(word);
 */
