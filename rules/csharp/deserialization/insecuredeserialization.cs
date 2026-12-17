using System;
using System.IO;
using Microsoft.AspNetCore.Mvc;

namespace Greenhouse.Portal
{
    public class SeedCartController : Controller
    {
        public IActionResult RestoreCart()
        {
            System.Runtime.Serialization.Formatters.Binary.BinaryFormatter reader = new System.Runtime.Serialization.Formatters.Binary.BinaryFormatter();
            byte[] cartBlob = Convert.FromBase64String(Request.Cookies["seedcart"]);
            var buffer = new MemoryStream(cartBlob);
            // ruleid: vygl.csharp.deserialization.insecuredeserialization
            object cart = reader.Deserialize(buffer);
            return Json(cart);
        }

        public IActionResult ImportLayout()
        {
            System.Runtime.Serialization.Formatters.Soap.SoapFormatter soap = new System.Runtime.Serialization.Formatters.Soap.SoapFormatter();
            // ruleid: vygl.csharp.deserialization.insecuredeserialization
            object layout = soap.Deserialize(Request.Body);
            return Json(layout);
        }

        public IActionResult LoadViewState()
        {
            System.Web.UI.LosFormatter los = new System.Web.UI.LosFormatter();
            string packed = Request.Form["__plantstate"];
            // ruleid: vygl.csharp.deserialization.insecuredeserialization
            object state = los.Deserialize(packed);
            return Json(state);
        }

        public object LoadSnapshotFromDisk(string snapshotPath)
        {
            System.Runtime.Serialization.Formatters.Binary.BinaryFormatter reader = new System.Runtime.Serialization.Formatters.Binary.BinaryFormatter();
            byte[] onDisk = System.IO.File.ReadAllBytes(snapshotPath);
            // ruleid: vygl.csharp.deserialization.insecuredeserialization
            return reader.UnsafeDeserialize(new MemoryStream(onDisk), null);
        }

        public object LoadBuiltInCatalogue()
        {
            System.Runtime.Serialization.Formatters.Binary.BinaryFormatter reader = new System.Runtime.Serialization.Formatters.Binary.BinaryFormatter();
            Stream embedded = typeof(SeedCartController).Assembly.GetManifestResourceStream("Greenhouse.catalogue.bin");
            // Data shipped inside the assembly, never supplied by a client.
            // ok: vygl.csharp.deserialization.insecuredeserialization
            return reader.Deserialize(embedded);
        }

        public IActionResult RestoreCartAsJson()
        {
            string cartText = Request.Cookies["seedcart"];
            // ok: vygl.csharp.deserialization.insecuredeserialization
            var cart = System.Text.Json.JsonSerializer.Deserialize<SeedCart>(cartText);
            return Json(cart);
        }
    }
}
