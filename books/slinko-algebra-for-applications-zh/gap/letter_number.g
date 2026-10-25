# Support functions for Slinko Appendix A, section 9.2.3.
# Run from the book root: Read("gap/letter_number.g");
# GAP 4 standard library IntChar / CharInt are used; no external files needed.

LtoN := function(ch)
    if not IsChar(ch) or ch < 'A' or ch > 'Z' then
        Print("Out of range\n");
        return -1;
    fi;
    return IntChar(ch) - 65;
end;

NtoL := function(n)
    if not IsInt(n) then
        Error("NtoL expects an integer");
    fi;
    return CharInt((n mod 26) + 65);
end;

LtoN1 := function(ch)
    if not IsChar(ch) or ch < 'A' or ch > 'Z' then
        Print("Out of range\n");
        return -1;
    fi;
    return IntChar(ch) - 65 + 11;
end;

NtoL1 := function(n)
    if not IsInt(n) or n < 11 or n > 36 then
        Error("NtoL1 expects a two-digit code from 11 to 36");
    fi;
    return CharInt((n - 11) + 65);
end;

CNtoL1 := function(n)
    local chars, pair, output, i;

    if not IsInt(n) or n <= 0 then
        Error("CNtoL1 expects a positive integer composed of 11..36 pairs");
    fi;
    chars := [];
    while n > 0 do
        pair := n mod 100;
        if pair < 11 or pair > 36 then
            Error("CNtoL1 encountered an invalid two-digit letter code");
        fi;
        Add(chars, NtoL1(pair));
        n := QuoInt(n, 100);
    od;
    output := "";
    i := Length(chars);
    while i > 0 do
        Add(output, chars[i]);
        if i > 1 then
            Add(output, ' ');
        fi;
        i := i - 1;
    od;
    return output;
end;

# Deterministic smoke tests; failures abort the GAP script.
if LtoN('A') <> 0 or LtoN('Z') <> 25 then
    Error("LtoN smoke test failed");
fi;
if NtoL(26) <> 'A' or NtoL(-1) <> 'Z' then
    Error("NtoL smoke test failed");
fi;
if LtoN1('A') <> 11 or LtoN1('Z') <> 36 then
    Error("LtoN1 smoke test failed");
fi;
if NtoL1(11) <> 'A' or NtoL1(36) <> 'Z' then
    Error("NtoL1 smoke test failed");
fi;
if CNtoL1(1112131415161718192021222324252627282930313233343536)
    <> "A B C D E F G H I J K L M N O P Q R S T U V W X Y Z" then
    Error("CNtoL1 smoke test failed");
fi;
