package edu.gatech.seclass;

public class MyString implements MyStringInterface {
    String Mystring;
    public String getString() {
        return Mystring;
    }
    public void setString(String string) throws IllegalArgumentException {
        if (string == easterEgg){ throw new IllegalArgumentException(); }
        this.Mystring = string;
    }
    public int countAlphabeticWords() throws NullPointerException {
        String str = getString();
        if (str == null || str.isEmpty()) { throw new NullPointerException(); }


        String[] splitStr = str.split("\\s+");
        int count = 0;
// Reference: https://www.java67.com/2016/09/3-ways-to-count-words-in-java-string.html
        for (int j=0; j< splitStr.length; j++) {
            String temp = splitStr[j];
            boolean isWord = false;
            int end = temp.length() - 1;
            for (int i = 0; i < temp.length(); i++) {
                if (Character.isLetter(temp.charAt(i)) && i != end) {
                    isWord = true;
                } else if (!Character.isLetter(temp.charAt(i)) && isWord) {
                    count++;
                    isWord = false;
                } else if (Character.isLetter(temp.charAt(i)) && i == end) {
                    count++;
                }
            }
        }
        System.out.println(count);
        return count;

    }

    public String addNumber(int n, boolean flip) throws NullPointerException, IllegalArgumentException {
        String str = getString();
        String nstr = "";
        String temps = "";
        String[] splitStr = str.split("\\s+");
        if (str == null) { throw new NullPointerException(); }
        if (str != null && n<0) { throw new IllegalArgumentException(); }
        if (flip) {
            for (int i=0; i< splitStr.length; i++) {
                String temp = splitStr[i];
                int length = temp.length();
                if (!Character.isDigit(temp.charAt(length-1)) && Character.isDigit(temp.charAt(0))){
                    temps = temp.substring(0,length-1);
                    String revtemp = new StringBuilder(temps).reverse().toString();
                    int x = Integer.parseInt(revtemp) + n;
                    String ntemp = Integer.toString(x);
                    splitStr[i] = ntemp + temp.substring(length-1);
                }
                else if (Character.isDigit(temp.charAt(length-1)) && !Character.isDigit(temp.charAt(0))){
                    temps = temp.substring(1,length);
                    String revtemp = new StringBuilder(temps).reverse().toString();
                    int x = Integer.parseInt(revtemp) + n;
                    String ntemp = Integer.toString(x);
                    splitStr[i] = temp.substring(0) + ntemp;
                }
                else if (temp.matches("-?\\d+(\\.\\d+)?")) {
                    String revtemp = new StringBuilder(temp).reverse().toString();
                    int x =Integer.parseInt(revtemp) + n;
                    String ntemp = Integer.toString(x);
                    splitStr[i] = ntemp;
                }

// Reference: https://stackoverflow.com/questions/1102891/how-to-check-if-a-string-is-numeric-in-java
// Reference: https://stackoverflow.com/questions/7569335/reverse-a-string-in-java
// Reference: https://attacomsian.com/blog/java-convert-array-to-string

            } nstr = String.join(" ", splitStr);
            }
        if (!flip) {
            for (int i=0; i< splitStr.length; i++) {
                String temp = splitStr[i];
                int length = temp.length();
                if (!Character.isDigit(temp.charAt(length-1)) && Character.isDigit(temp.charAt(0))){
                    temps = temp.substring(0,length-1);

                    int x = Integer.parseInt(temps) + n;
                    String ntemp = Integer.toString(x);
                    splitStr[i] = ntemp + temp.substring(length-1);
                }
                else if (Character.isDigit(temp.charAt(length-1)) && !Character.isDigit(temp.charAt(0))){
                    temps = temp.substring(1,length);

                    int x = Integer.parseInt(temps) + n;

                    String ntemp = Integer.toString(x);
                    String y = temp.substring(0,1);
                    splitStr[i] = y + ntemp;

                }
                else if (temp.matches("-?\\d+(\\.\\d+)?")) {

                    int x =Integer.parseInt(temp) + n;
                    String ntemp = Integer.toString(x);

                    splitStr[i] = ntemp;
                }
            }

            nstr = String.join(" ", splitStr);
        }
        System.out.println(nstr);
        return nstr;
    }

    public void convertDigitsToNamesInSubstring(int firstPosition, int finalPosition)
            throws NullPointerException,IllegalArgumentException,MyIndexOutOfBoundsException {
        String str = getString();
        String nstr = "";
        if (str == null)
        {
            throw new NullPointerException();
        }
        if ((firstPosition<1 || firstPosition>finalPosition) && str != null)
        {
            throw new IllegalArgumentException();
        }
        if (finalPosition>str.length() && firstPosition>=1 && firstPosition<=finalPosition && str!=null)
        {
            throw new MyIndexOutOfBoundsException();
        }

        String[] digitnames = new String[] {"Zero", "One", "Two", "Three", "Four", "Five", "Six",
                "Seven", "Eight", "Nine"};
// Reference: https://www.javatpoint.com/java-program-number-to-word
        String[] splitStr = str.split("");
        for (int i=firstPosition-1; i<finalPosition; i++) {
            String temp = splitStr[i];
            if (temp.matches("-?\\d+(\\.\\d+)?")) {

                int x =Integer.parseInt(temp);
                splitStr[i] = digitnames[x];
            }

        }
        Mystring = String.join("", splitStr);
        System.out.println(Mystring);

    }
    }




