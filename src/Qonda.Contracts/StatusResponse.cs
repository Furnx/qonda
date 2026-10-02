namespace Qonda.Contracts;

/// <summary>What <c>GET /api/status</c> returns: proof that the backend is running.</summary>
public sealed record StatusResponse(string Message, DateTimeOffset ServerTime, string EnvironmentName);
