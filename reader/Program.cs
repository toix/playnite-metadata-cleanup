// Dumps every collection of a LiteDB 4 file as JSON lines: one document per line.
using System;
using System.IO;
using LiteDB;

if (args.Length != 2) { Console.Error.WriteLine("usage: reader <db file> <out file>"); return 1; }
using var database = new LiteDatabase($"Filename={args[0]};Mode=ReadOnly");
using var writer = new StreamWriter(args[1]);
foreach (var collectionName in database.GetCollectionNames())
{
    foreach (var document in database.GetCollection(collectionName).FindAll())
    {
        document["_collection"] = collectionName;
        writer.WriteLine(JsonSerializer.Serialize(document, false, true));
    }
}
return 0;
