using System.Net.Http.Json;

using Microsoft.AspNetCore.Mvc.Testing;

using Qonda.Contracts;
using Qonda.Server.Components;

namespace Qonda.Server.Tests;

// WebApplicationFactory starts the whole server in memory, so tests call it over HTTP
// without opening a real port. Its type argument can be any public type from the
// server project. App is used because the learner app has its own Program class,
// which would make "Program" ambiguous here.
public sealed class StatusEndpointTests(WebApplicationFactory<App> factory)
    : IClassFixture<WebApplicationFactory<App>>
{
    [Fact]
    public async Task Status_endpoint_reports_that_the_backend_is_running()
    {
        var client = factory.CreateClient();

        var status = await client.GetFromJsonAsync<StatusResponse>(
            "/api/status", TestContext.Current.CancellationToken);

        Assert.NotNull(status);
        Assert.Equal("Qonda's backend is running.", status.Message);
        Assert.Equal("Development", status.EnvironmentName);
    }
}
