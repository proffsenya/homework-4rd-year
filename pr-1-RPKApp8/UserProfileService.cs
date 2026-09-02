using System.Collections.Generic;

namespace RefactoringExample
{
    public class UserProfileService
    {
        public Dictionary<string, object> GetProfile(int userId)
        {
            return new Dictionary<string, object>
            {
                { "name", "John Doe" },
                { "email", "john@example.com" }
            };
        }
    }
}
