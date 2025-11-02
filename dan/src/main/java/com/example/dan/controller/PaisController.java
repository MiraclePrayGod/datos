package com.example.dan.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.example.dan.model.Pais;
import com.example.dan.service.PaisService;

@RestController
@RequestMapping("/pais")
public class PaisController {

    @Autowired
    private PaisService paisService;

    @PostMapping
    public Pais crearPais(@RequestBody Pais pais){
        return paisService.crearPais(pais);
    }
    @GetMapping
    public List<Pais> ObtenerPaises (){
        return paisService.ObtenerPaises();
    }
    @GetMapping("/{id}")
    public ResponseEntity<Pais> ObtenerPaisById(@PathVariable Long id){
        return paisService.ObtenerPaisById(id)
                .map(pais->ResponseEntity.ok().body(pais))
                .orElse(ResponseEntity.notFound().build());
    }

    @PutMapping("/{id}")
    public ResponseEntity<Pais> actactualuizaPais(@PathVariable Long id, @RequestBody Pais pais){
        try{
            Pais paisAct= paisService.actualuizaPais(id, pais);
            return ResponseEntity.ok(paisAct);
        }catch(RuntimeException e){
            return ResponseEntity.notFound().build();
        }
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<?> eliminarPais(@PathVariable Long id){
        try{
            paisService.eliminarPais(id);
            return ResponseEntity.ok().build();
        }catch (RuntimeException e){
            return ResponseEntity.notFound().build();
        }
    }

}

