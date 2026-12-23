using Xunit;

namespace Azesp.Sample.Tests;

public class LibraryTests
{
    [Fact]
    [Trait("Description", "The library reports its generated assembly name.")]
    [Trait("Category", "Unit")]
    [Trait("Scenario", "Positive")]
    public void LibraryLoads() => Assert.Equal("Azesp.Sample", LibraryMarker.GetAssemblyName());
}
