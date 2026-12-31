// Prints every enum in an assembly whose name contains the filter, read from the metadata tables only.
using System;
using System.IO;
using System.Reflection.Metadata;
using System.Reflection.PortableExecutable;

using var stream = File.OpenRead(args[0]);
using var peReader = new PEReader(stream);
var metadata = peReader.GetMetadataReader();
foreach (var typeHandle in metadata.TypeDefinitions)
{
    var typeDefinition = metadata.GetTypeDefinition(typeHandle);
    var typeName = metadata.GetString(typeDefinition.Name);
    if (typeDefinition.BaseType.Kind != HandleKind.TypeReference || !typeName.Contains(args[1])) continue;
    var baseType = metadata.GetTypeReference((TypeReferenceHandle)typeDefinition.BaseType);
    if (metadata.GetString(baseType.Name) != "Enum") continue;
    Console.WriteLine($"{metadata.GetString(typeDefinition.Namespace)}.{typeName}");
    foreach (var fieldHandle in typeDefinition.GetFields())
    {
        var field = metadata.GetFieldDefinition(fieldHandle);
        var constantHandle = field.GetDefaultValue();
        if (constantHandle.IsNil) continue;
        var blobReader = metadata.GetBlobReader(metadata.GetConstant(constantHandle).Value);
        Console.WriteLine($"  {blobReader.ReadInt32()} {metadata.GetString(field.Name)}");
    }
}
