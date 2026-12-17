namespace Greenhouse.Directory
{
    public class StaffLookup
    {
        private const string StaffRoot = "LDAP://dc=greenhouse,dc=example";

        public object FindByBadge(string badgeId)
        {
            // ruleid: vygl.csharp.injection.ldapinjection
            var finder = new System.DirectoryServices.DirectorySearcher("(employeeNumber=" + badgeId + ")");
            return finder.FindOne();
        }

        public object FindByNickname(string nickname)
        {
            System.DirectoryServices.DirectorySearcher finder = new System.DirectoryServices.DirectorySearcher();
            // ruleid: vygl.csharp.injection.ldapinjection
            finder.Filter = "(&(objectClass=person)(displayName=" + nickname + "))";
            return finder.FindAll();
        }

        public object OpenTeamNode(string teamName)
        {
            string nodePath = StaffRoot.Replace("dc=greenhouse", "ou=" + teamName + ",dc=greenhouse");
            // ruleid: vygl.csharp.injection.ldapinjection
            return new System.DirectoryServices.DirectoryEntry(nodePath);
        }

        public object QueryOverProtocol(string mailbox)
        {
            string filter = $"(mail={mailbox})";
            // ruleid: vygl.csharp.injection.ldapinjection
            return new System.DirectoryServices.Protocols.SearchRequest("dc=greenhouse,dc=example", filter, System.DirectoryServices.Protocols.SearchScope.Subtree);
        }

        public object AllGardeners()
        {
            System.DirectoryServices.DirectorySearcher finder = new System.DirectoryServices.DirectorySearcher();
            // ok: vygl.csharp.injection.ldapinjection
            finder.Filter = "(&(objectClass=person)(title=Gardener))";
            return finder.FindAll();
        }

        public object RootNode()
        {
            // ok: vygl.csharp.injection.ldapinjection
            return new System.DirectoryServices.DirectoryEntry(StaffRoot);
        }

        public int CountMatches(string surname, System.Collections.Generic.List<string> cachedSurnames)
        {
            // Caller input is only compared in memory, it never reaches the directory.
            // ok: vygl.csharp.injection.ldapinjection
            return cachedSurnames.FindAll(s => s == surname).Count;
        }
    }
}
