package edu.gatech.seclass;

import org.junit.After;
import org.junit.Before;
import org.junit.Test;

import static org.junit.Assert.assertEquals;

/**
 * Junit test class created for use in Georgia Tech CS6300.
 *
 * This class is provided to interpret your grades via junit tests
 * and as a reminder, should NOT be posted in any public repositories,
 * even after the class has ended.
 *
 */

public class MyStringTest {

    private MyStringInterface mystring;

    @Before
    public void setUp() {
        mystring = new MyString();
    }

    @After
    public void tearDown() {
        mystring = null;
    }

    @Test
    // Description: First count number example in the interface documentation
    public void testCountAlphabeticWords1() {
        mystring.setString("My numbers are 11, 96, and thirteen");
        assertEquals(5, mystring.countAlphabeticWords());
    }

    @Test
    // Description: No alphabetic word
    public void testCountAlphabeticWords2() {
        mystring.setString("12, 34, 56, 789");
        assertEquals(0, mystring.countAlphabeticWords());
    }

    @Test(expected = NullPointerException.class)
    // Description: Test NullPointerException
    public void testCountAlphabeticWords3() {
        mystring.setString("");
        assertEquals(NullPointerException.class, mystring.countAlphabeticWords());
    }

    @Test(expected = NullPointerException.class)
    // Description: test NullPointerException
    public void testCountAlphabeticWords4() {
        mystring.setString(null);
        assertEquals(NullPointerException.class, mystring.countAlphabeticWords());
    }

    @Test
    // Description: First add number example in the interface documentation
    public void testAddNumber1() {
        mystring.setString("hello 90, bye 2");
        assertEquals("hello 92, bye 4", mystring.addNumber(2, false));
    }

    @Test
    // Description: Test flip ture, third example in the interface document
    public void testAddNumber2() {
        mystring.setString("hello 90, bye 2");
        assertEquals("hello 17, bye 10", mystring.addNumber(8, true));
    }

    @Test(expected = NullPointerException.class)
    // Description: Test NullPointerException
    public void testAddNumber3() {
        mystring.setString(null);
        assertEquals(NullPointerException.class, mystring.addNumber(2, false));
    }

    @Test(expected = IllegalArgumentException.class)
    // Description: Test IllegalArgumentException
    public void testAddNumber4() {
        mystring.setString("hello 90, bye 2");
        assertEquals(IllegalArgumentException.class, mystring.addNumber(-2, false));
    }

    @Test
    // Description: Test no comma
    public void testAddNumber5() {
        mystring.setString("hello 90 bye 2");
        assertEquals("hello 17 bye 10", mystring.addNumber(8, true));
    }

    @Test
    // Description: Test start with -, second example in document
    public void testAddNumber6() {
        mystring.setString("-12345");
        assertEquals("-12355", mystring.addNumber(10, false));
    }

    @Test
    // Description: First convert digits example in the interface documentation
    public void testConvertDigitsToNamesInSubstring1() {
        mystring.setString("I'd b3tt3r put s0me d161ts in this 5tr1n6, right?");
        mystring.convertDigitsToNamesInSubstring(17, 23);
        assertEquals("I'd b3tt3r put sZerome dOneSix1ts in this 5tr1n6, right?", mystring.getString());
    }

    @Test
    // Description: Second example in document
    public void testConvertDigitsToNamesInSubstring2() {
        mystring.setString("abc416d");
        mystring.convertDigitsToNamesInSubstring(2, 7);
        assertEquals("abcFourOneSixd", mystring.getString());
    }

    @Test(expected = NullPointerException.class)
    // Description: Test NullPointerException
    public void testConvertDigitsToNamesInSubstring3() {
        mystring.setString(null);
        mystring.convertDigitsToNamesInSubstring(2, 7);
        assertEquals(NullPointerException.class, mystring.getString());
    }

    @Test(expected = IllegalArgumentException.class)
    // Description: Test IllegalArgumentException, firstPosition < 1
    public void testConvertDigitsToNamesInSubstring4() {
        mystring.setString("abc416d");
        mystring.convertDigitsToNamesInSubstring(-2, 7);
        assertEquals(IllegalArgumentException.class, mystring.getString());
    }

    @Test(expected = IllegalArgumentException.class)
    // Description: Test IllegalArgumentException, firstPosition > finalPosition
    public void testConvertDigitsToNamesInSubstring5() {
        mystring.setString("abc416d");
        mystring.convertDigitsToNamesInSubstring(7, 2);
        assertEquals(IllegalArgumentException.class, mystring.getString());
    }

    @Test(expected = MyIndexOutOfBoundsException.class)
    // Description: Test MyIndexOutOfBoundsException
    public void testConvertDigitsToNamesInSubstring6() {
        mystring.setString("abc416d");
        mystring.convertDigitsToNamesInSubstring(2, 100);
        assertEquals(MyIndexOutOfBoundsException.class, mystring.getString());
    }
}
