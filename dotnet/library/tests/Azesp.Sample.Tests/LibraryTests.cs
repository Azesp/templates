using Xunit;
namespace Azesp.Sample.Tests;
public class LibraryTests { [Fact] public void LibraryLoads() => Assert.Equal("Azesp.Sample", typeof(LibraryMarker).Assembly.GetName().Name); }
