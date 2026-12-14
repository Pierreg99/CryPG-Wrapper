if (Wrapper.Add(-42,2)!=-40 || Wrapper.Add(20,22)!=42) throw new Exception("ABI");
try { Wrapper.Add(int.MaxValue,1); }
catch (OverflowException) { Console.WriteLine("C# P/Invoke smoke passed"); return; }
throw new Exception("overflow accepted");
